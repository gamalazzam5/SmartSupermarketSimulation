import java.util.Random;

/**
 * Random customer behaviour. Plain Java: no AnyLogic or UI dependency.
 *
 * Each kind of draw has its own seeded stream, and every customer's values are drawn
 * on arrival, so customer number n is the same person in every scenario that uses the
 * same seed (common random numbers). Changing a mean only rescales the same draws.
 */
public class DemandGenerator implements java.io.Serializable {

	private static final long serialVersionUID = 1L;

	/** Interval used when the arrival rate is zero: no customer within any run. */
	public static final double NO_ARRIVALS = 1.0e9;

	private final Random arrivals;
	private final Random items;
	private final Random sections;
	private final Random shopping;
	private final Random checkout;

	public DemandGenerator(long seed) {
		arrivals = stream(seed, 1);
		items = stream(seed, 2);
		sections = stream(seed, 3);
		shopping = stream(seed, 4);
		checkout = stream(seed, 5);
	}

	private static Random stream(long seed, int id) {
		// Scramble, so that neighbouring seeds do not give related sequences.
		Random mixer = new Random(seed * 31 + id);
		mixer.nextLong();
		return new Random(mixer.nextLong());
	}

	/** Exponential time to the next arrival (Poisson arrivals), in minutes. */
	public double nextInterarrival(double ratePerHour) {
		double u = arrivals.nextDouble();
		if (ratePerHour <= 0)
			return NO_ARRIVALS;
		return -Math.log(1 - u) * 60.0 / ratePerHour;
	}

	/** 1 + Poisson(mean - 1), so every customer has at least one item. */
	public int nextItems(double mean) {
		double limit = Math.exp(-Math.max(0, mean - 1));
		double product = items.nextDouble();
		int n = 0;
		while (product > limit) {
			product *= items.nextDouble();
			n++;
		}
		return 1 + n;
	}

	/** Between one and three different shop sections, in walking order. */
	public int[] nextSections(int sectionCount) {
		int wanted = 1 + sections.nextInt(3);
		boolean[] chosen = new boolean[sectionCount];
		for (int picked = 0; picked < wanted;) {
			int s = sections.nextInt(sectionCount);
			if (!chosen[s]) {
				chosen[s] = true;
				picked++;
			}
		}
		int[] route = new int[wanted];
		for (int s = 0, k = 0; s < sectionCount; s++)
			if (chosen[s])
				route[k++] = s;
		return route;
	}

	/** Triangular(0.4, 0.9, 1.7) x mean, whose expected value is the mean. */
	public double nextShoppingTime(double mean) {
		return mean * triangular(shopping.nextDouble(), 0.4, 0.9, 1.7);
	}

	/** Triangular(0.6, 1.0, 1.4) with expected value 1: how slow this checkout is. */
	public double nextCheckoutFactor() {
		return triangular(checkout.nextDouble(), 0.6, 1.0, 1.4);
	}

	/**
	 * Checkout duration: half is fixed (greeting, payment), half grows with the basket.
	 * Its expected value is meanCheckout x stationFactor.
	 */
	public static double checkoutTime(double meanCheckout, double randomFactor, int itemCount,
			double meanItems, double stationFactor) {
		double basket = 0.5 + 0.5 * itemCount / Math.max(1, meanItems);
		return meanCheckout * randomFactor * basket * stationFactor;
	}

	/** Inverse transform of the triangular distribution. */
	public static double triangular(double u, double min, double mode, double max) {
		double split = (mode - min) / (max - min);
		if (u < split)
			return min + Math.sqrt(u * (max - min) * (mode - min));
		return max - Math.sqrt((1 - u) * (max - min) * (max - mode));
	}
}
