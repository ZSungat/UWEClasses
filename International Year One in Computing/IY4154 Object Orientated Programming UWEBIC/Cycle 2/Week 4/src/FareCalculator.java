class Journey {
    public int zone;
    public double fare;

    public double getFare() {
        return fare;
    }

    public void setZone(int z) {
        zone = z;
    }
}


public class FareCalculator {
    private double baseRate;
    private double capAmount;
    
    public double calculate(Journey j) {
        return baseRate * j.zone;
    }
    
    public double applyCap(Journey j){
        return Math.min(j.fare, capAmount);
    }
}