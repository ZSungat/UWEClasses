public class WorksheetA_TemperatureAdvice {
    public static void main(String[] args) {
        int temperature = 20;

        String advice;

        // below this, most people need a proper winter coat,
        // and ice on roads and pavements becomes a real risk.
        if (temperature < 10) {
            advice = "Cold: wear a heavy coat/sweater, hat and gloves.";
        }
        

        // between 10 and 19 is cool but comfortable for walking,
        // so a light jacket is enough. At 20 and above, a jacket is too warm.
        else if (temperature < 20) {
            advice = "Mild: a light jacket or jumper will do.";
        }


        // up to 27 is pleasant in short sleeves, but from 28
        // upwards heat becomes a health concern (dehydration, sunburn).
        else if (temperature < 28) {
            advice = "Warm: t-shirt, carry a water bottle.";
        } else {
            advice = "Hot: stay in the shade, drink  of water, use sunscreen.";
        }

        System.out.println("\nTemperature: " + temperature + "°C");
        System.out.println("Advice: " + advice);
    
    }
}
