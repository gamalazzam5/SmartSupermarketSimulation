/**
 * Statistics of one simulation run. Plain Java: no AnyLogic or UI dependency.
 *
 * Every state change passes the current model time (minutes), so that time-weighted
 * values (queue length, busy time, open time) are integrated exactly.
 */
public class StoreStats implements java.io.Serializable {

	private static final long serialVersionUID = 1L;

	private final boolean[] busy;
	private final double[] busyTime;
	private final double[] openTime;
	private int cashiers;
	private double lastTime;

	private int entered;
	private int shoppingDone;
	private int serviceStarted;
	private int checkoutDone;
	private int exited;

	private int queueLength;
	private int maxQueueLength;
	private double queueArea;

	private double shoppingSum;
	private double waitSum;
	private double waitMax;
	private double totalTimeSum;

	public StoreStats(int maxStations, int cashiers) {
		busy = new boolean[maxStations];
		busyTime = new double[maxStations];
		openTime = new double[maxStations];
		this.cashiers = clampCashiers(cashiers);
	}

	/** Integrates the state that held since the previous call. */
	public void advance(double now) {
		double dt = now - lastTime;
		if (dt <= 0)
			return;
		queueArea += queueLength * dt;
		// Only a queue that lasted a positive time counts: a customer who finds a
		// free cashier passes through the queue block in zero time.
		maxQueueLength = Math.max(maxQueueLength, queueLength);
		for (int i = 0; i < busy.length; i++) {
			if (busy[i])
				busyTime[i] += dt;
			if (isOpen(i))
				openTime[i] += dt;
		}
		lastTime = now;
	}

	public void customerEntered(double now) {
		advance(now);
		entered++;
	}

	public void joinedQueue(double now, double shoppingDuration) {
		advance(now);
		shoppingDone++;
		shoppingSum += shoppingDuration;
		queueLength++;
	}

	/** Takes the customer out of the queue and returns the station that serves them. */
	public int startService(double now, double waited) {
		advance(now);
		queueLength--;
		serviceStarted++;
		waitSum += waited;
		waitMax = Math.max(waitMax, waited);
		int station = freeStation();
		busy[station] = true;
		return station;
	}

	public void finishService(double now, int station) {
		advance(now);
		busy[station] = false;
		checkoutDone++;
	}

	public void customerExited(double now, double timeInStore) {
		advance(now);
		exited++;
		totalTimeSum += timeInStore;
	}

	/** A closing station finishes its current customer before it stops counting as open. */
	public void setCashiers(double now, int count) {
		advance(now);
		cashiers = clampCashiers(count);
	}

	private int clampCashiers(int count) {
		return Math.max(1, Math.min(busy.length, count));
	}

	private int freeStation() {
		for (int i = 0; i < busy.length; i++)
			if (!busy[i])
				return i;
		throw new IllegalStateException("No free checkout station");
	}

	public boolean isBusy(int station) { return busy[station]; }
	public boolean isOpen(int station) { return station < cashiers || busy[station]; }
	public int cashiers() { return cashiers; }
	public int stations() { return busy.length; }

	public int entered() { return entered; }
	public int shoppingDone() { return shoppingDone; }
	public int serviceStarted() { return serviceStarted; }
	public int checkoutDone() { return checkoutDone; }
	public int exited() { return exited; }
	public int inside() { return entered - exited; }
	public int queueLength() { return queueLength; }

	public int busyCount() {
		int n = 0;
		for (boolean b : busy)
			if (b)
				n++;
		return n;
	}

	/** Average over customers who started checkout. */
	public double averageWait() { return ratio(waitSum, serviceStarted); }
	public double maxWait() { return waitMax; }
	/** Average over customers who finished shopping. */
	public double averageShopping() { return ratio(shoppingSum, shoppingDone); }
	/** Average over customers who left the store. */
	public double averageTimeInStore() { return ratio(totalTimeSum, exited); }

	// The getters below add the time since the last event without storing it, so the
	// animation can call them at any moment without changing the statistics.

	public int maxQueueLength(double now) {
		return now > lastTime ? Math.max(maxQueueLength, queueLength) : maxQueueLength;
	}

	public double averageQueueLength(double now) {
		return ratio(queueArea + queueLength * since(now), now);
	}

	/** Busy time / open time x 100 for one station; 0 if it was never open. */
	public double utilization(int station, double now) {
		return 100 * ratio(busyUntil(station, now), openUntil(station, now));
	}

	/** Total busy time / total open time x 100 over all stations. */
	public double averageUtilization(double now) {
		double b = 0, o = 0;
		for (int i = 0; i < busy.length; i++) {
			b += busyUntil(i, now);
			o += openUntil(i, now);
		}
		return 100 * ratio(b, o);
	}

	public double throughputPerHour(double now) { return ratio(checkoutDone * 60.0, now); }

	private double since(double now) { return Math.max(0, now - lastTime); }

	private double busyUntil(int station, double now) {
		return busyTime[station] + (busy[station] ? since(now) : 0);
	}

	private double openUntil(int station, double now) {
		return openTime[station] + (isOpen(station) ? since(now) : 0);
	}

	private static double ratio(double a, double b) { return b > 0 ? a / b : 0; }
}
