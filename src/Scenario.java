/**
 * The scenarios compared by the Parameter Variation experiment.
 * Shopping time (12 min), checkout time (3 min) and items (8) are the same in all of them.
 */
public class Scenario implements java.io.Serializable {

	private static final long serialVersionUID = 1L;

	/** Independent random-number seeds per scenario: BASE_SEED, BASE_SEED + 1, ... */
	public static final int REPLICATIONS = 10;
	public static final long BASE_SEED = 42;

	public final String name;
	public final int cashiers;
	public final double arrivalsPerHour;

	public Scenario(String name, int cashiers, double arrivalsPerHour) {
		this.name = name;
		this.cashiers = cashiers;
		this.arrivalsPerHour = arrivalsPerHour;
	}

	public static Scenario[] all() {
		return new Scenario[] {
				new Scenario("S1 Normal Day", 3, 30),
				new Scenario("S2 Peak Hours", 3, 50),
				new Scenario("S3 More Cashiers", 5, 30),
				new Scenario("S4 High Demand", 3, 75),
				new Scenario("S5 Peak + 5 Cashiers", 5, 50),
				new Scenario("S6 High Demand + 5 Cashiers", 5, 75),
		};
	}

	/** Run index of a Parameter Variation experiment to scenario number. */
	public static int scenarioOf(int run) { return run / REPLICATIONS; }

	public static long seedOf(int run) { return BASE_SEED + run % REPLICATIONS; }

	public static Scenario ofRun(int run) { return all()[scenarioOf(run)]; }
}
