public class WorksheetA {

    public static double circleArea(double radius) {
        return Math.PI * radius * radius;
    }
    public static boolean isEven(int number) {
        return number % 2 == 0;
    }
    public static boolean isPositive(int number) {
        return number > 0;
    }
    public static String getMessage(int mark) {
        if (mark >= 50) {
            return "Pass";
        } else {
            return "Fail";
        }
    }


    public static void main(String[] args) {
        System.out.println("Rounded 4.6: " + Math.round(4.6));
        // Math.round(double) returns a long (not a double), so there is no ".0".
        // (Math.round(float) returns an int.)

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");
    
        double area = circleArea(3.0);
        System.out.println("Area: " + area);

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");

        System.out.println(isEven(4));      // true
        System.out.println(isEven(7));      // false
        System.out.println(isPositive(5));  // true
        System.out.println(isPositive(-3));         // false

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");


        System.out.println("GradeMessage has to compile error, with an error to the effect of “GradeMessage.java:8: error: missing return statement");
        System.out.println("""
                           A method declared to return a String is promising that every call will hand back a String. The compiler checks that promise by 
                           following the structure of your code, not by reasoning about what the conditions mean. It sees this:
                           
                           If mark >= 50, we return "Pass".
                           Otherwise, if mark < 50, we run an empty block, which doesn't return anything.
                           Then execution falls off the end of the method with no value.
                           
                           A fixed version would be:
                           if (mark >= 50) {
                               return "Pass";
                           } else {
                               return "Fail";
                           }
                           """
        //
        );
        System.out.println(getMessage(72));
    }
}