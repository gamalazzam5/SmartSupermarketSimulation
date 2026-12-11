import java.util.Arrays;

/**
 * Unit tests for the plain-Java simulation logic (no AnyLogic needed).
 * Run with tests\run-tests.ps1.
 */
public class DomainTests {

	private static int passed, failed;

	public static void main(String[] args) {
		emptyStatisticsAreZeroNotNaN();
		waitingAverageUsesCustomersWhoStartedService();
		timeInStoreAverageUsesCustomersWhoExited();
		utilizationIsBusyOverOpenTime();
		zeroDurationQueueDoesNotCountAsMaximum();
		queueAverageIsTimeWeighted();
		closingStationStaysOpenUntilItsCustomerLeaves();
		reducedCapacityNeverRunsOutOfStations();
		cashierCountIsClamped();
		enteredEqualsInsidePlusExited();
		readingStatisticsDoesNotChangeThem();
		interarrivalMeanMatchesRate();
		zeroRateGivesNoArrivals();
		shoppingMeanMatchesParameter();
		checkoutMeanMatchesParameter();
		itemsAreAtLeastOneWithRequestedMean();
		sectionRoutesAreDistinctAndOrdered();
		sameSeedGivesSameCustomers();
		changingRateOnlyRescalesArrivals();
		scenarioRunsMapToScenarioAndSeed();

		System.out.println(passed + " passed, " + failed + " failed");
		System.exit(failed == 0 ? 0 : 1);
	}

	static void emptyStatisticsAreZeroNotNaN() {
		StoreStats s = new StoreStats(8, 3);
		check("empty stats are zero", s.averageWait() == 0 && s.averageTimeInStore() == 0
				&& s.averageShopping() == 0 && s.averageUtilization(0) == 0
				&& s.averageQueueLength(0) == 0 && s.throughputPerHour(0) == 0);
	}

	static void waitingAverageUsesCustomersWhoStartedService() {
		StoreStats s = new StoreStats(8, 1);
		s.joinedQueue(0, 5);
		s.startService(0, 0);
		s.joinedQueue(1, 5);
		s.joinedQueue(2, 5); // still waiting: must not dilute the average
		s.finishService(5, 0);
		s.startService(5, 4);
		check("average wait", near(s.averageWait(), 2));
		check("max wait", near(s.maxWait(), 4));
	}

	static void timeInStoreAverageUsesCustomersWhoExited() {
		StoreStats s = new StoreStats(8, 1);
		s.customerEntered(0);
		s.customerEntered(1);
		s.customerExited(10, 10);
		check("average time in store", near(s.averageTimeInStore(), 10));
	}

	static void utilizationIsBusyOverOpenTime() {
		StoreStats s = new StoreStats(8, 2);
		s.joinedQueue(0, 1);
		int station = s.startService(0, 0);
		s.finishService(6, station);
		check("station 0 busy 6 of 10", near(s.utilization(0, 10), 60));
		check("station 1 idle", near(s.utilization(1, 10), 0));
		check("closed station", near(s.utilization(5, 10), 0));
		check("average over open stations", near(s.averageUtilization(10), 30));
	}

	static void zeroDurationQueueDoesNotCountAsMaximum() {
		StoreStats s = new StoreStats(8, 1);
		s.joinedQueue(3, 1);
		s.startService(3, 0);
		check("pass-through is not a queue", s.maxQueueLength(10) == 0);
	}

	static void queueAverageIsTimeWeighted() {
		StoreStats s = new StoreStats(8, 1);
		s.joinedQueue(0, 1);
		s.startService(5, 5);
		check("time-weighted queue", near(s.averageQueueLength(10), 0.5));
		check("maximum queue", s.maxQueueLength(10) == 1);
	}

	static void closingStationStaysOpenUntilItsCustomerLeaves() {
		StoreStats s = new StoreStats(8, 2);
		s.joinedQueue(0, 1);
		s.joinedQueue(0, 1);
		s.startService(0, 0);
		int second = s.startService(0, 0);
		s.setCashiers(2, 1);
		check("busy station still open", s.isOpen(second));
		s.finishService(4, second);
		check("closed after service", !s.isOpen(second));
		check("fully busy while open", near(s.utilization(second, 10), 100));
	}

	static void reducedCapacityNeverRunsOutOfStations() {
		StoreStats s = new StoreStats(8, 3);
		for (int i = 0; i < 3; i++)
			s.joinedQueue(0, 1);
		s.startService(0, 0);
		s.startService(0, 0);
		s.startService(0, 0);
		s.setCashiers(1, 1);
		s.joinedQueue(2, 1);
		s.finishService(3, 0);
		check("freed lowest station is reused", s.startService(3, 1) == 0);
	}

	static void cashierCountIsClamped() {
		check("at least one cashier", new StoreStats(8, 0).cashiers() == 1);
		check("at most the number of stations", new StoreStats(8, 20).cashiers() == 8);
	}

	static void enteredEqualsInsidePlusExited() {
		StoreStats s = new StoreStats(8, 3);
		for (int i = 0; i < 5; i++)
			s.customerEntered(i);
		s.customerExited(9, 9);
		check("entered = inside + exited", s.entered() == s.inside() + s.exited());
	}

	static void readingStatisticsDoesNotChangeThem() {
		StoreStats s = new StoreStats(8, 1);
		s.joinedQueue(0, 1);
		int station = s.startService(0, 0);
		s.utilization(station, 100); // a reading ahead of the next event
		s.finishService(5, station);
		check("reading is side-effect free", near(s.utilization(station, 10), 50));
	}

	static void interarrivalMeanMatchesRate() {
		DemandGenerator g = new DemandGenerator(1);
		double sum = 0;
		for (int i = 0; i < 200_000; i++)
			sum += g.nextInterarrival(30);
		check("mean interarrival 2 min", Math.abs(sum / 200_000 - 2) < 0.03);
	}

	static void zeroRateGivesNoArrivals() {
		check("zero rate", new DemandGenerator(1).nextInterarrival(0) == DemandGenerator.NO_ARRIVALS);
	}

	static void shoppingMeanMatchesParameter() {
		DemandGenerator g = new DemandGenerator(2);
		double sum = 0;
		for (int i = 0; i < 200_000; i++)
			sum += g.nextShoppingTime(12);
		check("mean shopping 12 min", Math.abs(sum / 200_000 - 12) < 0.1);
	}

	static void checkoutMeanMatchesParameter() {
		DemandGenerator g = new DemandGenerator(3);
		double sum = 0;
		for (int i = 0; i < 200_000; i++)
			sum += DemandGenerator.checkoutTime(3, g.nextCheckoutFactor(), g.nextItems(8), 8, 1);
		check("mean checkout 3 min", Math.abs(sum / 200_000 - 3) < 0.03);
	}

	static void itemsAreAtLeastOneWithRequestedMean() {
		DemandGenerator g = new DemandGenerator(4);
		double sum = 0;
		int min = Integer.MAX_VALUE;
		for (int i = 0; i < 100_000; i++) {
			int n = g.nextItems(8);
			sum += n;
			min = Math.min(min, n);
		}
		check("items", min >= 1 && Math.abs(sum / 100_000 - 8) < 0.1);
	}

	static void sectionRoutesAreDistinctAndOrdered() {
		DemandGenerator g = new DemandGenerator(5);
		boolean ok = true;
		for (int i = 0; i < 1000; i++) {
			int[] r = g.nextSections(5);
			ok &= r.length >= 1 && r.length <= 3;
			for (int k = 1; k < r.length; k++)
				ok &= r[k] > r[k - 1];
		}
		check("routes", ok);
	}

	static void sameSeedGivesSameCustomers() {
		DemandGenerator a = new DemandGenerator(42), b = new DemandGenerator(42);
		boolean same = true;
		for (int i = 0; i < 100; i++)
			same &= a.nextInterarrival(30) == b.nextInterarrival(30)
					&& a.nextItems(8) == b.nextItems(8)
					&& Arrays.equals(a.nextSections(5), b.nextSections(5))
					&& a.nextShoppingTime(12) == b.nextShoppingTime(12)
					&& a.nextCheckoutFactor() == b.nextCheckoutFactor();
		check("reproducible", same);
	}

	static void changingRateOnlyRescalesArrivals() {
		DemandGenerator a = new DemandGenerator(7), b = new DemandGenerator(7);
		check("common random numbers", near(a.nextInterarrival(30), 2 * b.nextInterarrival(60)));
	}

	static void scenarioRunsMapToScenarioAndSeed() {
		check("first run", Scenario.scenarioOf(0) == 0 && Scenario.seedOf(0) == 42);
		check("second scenario starts over with the same seeds",
				Scenario.scenarioOf(Scenario.REPLICATIONS) == 1 && Scenario.seedOf(Scenario.REPLICATIONS) == 42);
	}

	private static boolean near(double a, double b) { return Math.abs(a - b) < 1e-9; }

	private static void check(String name, boolean ok) {
		if (ok)
			passed++;
		else {
			failed++;
			System.out.println("FAILED: " + name);
		}
	}
}
