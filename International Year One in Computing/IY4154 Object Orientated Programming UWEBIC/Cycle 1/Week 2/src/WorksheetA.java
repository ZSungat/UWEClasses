public class WorksheetA {

    public static void main(String[] args) {
            int wholeNumber = 17;
            double decimalNumber = wholeNumber;
            double price = 9.99;
            int wholePart = (int) price;

            double negativePrice = -9.99;
            System.out.println("\nwholeNumber as double: " + decimalNumber);
            System.out.println("price truncated: " + wholePart);
            System.out.println("Taking a variable 'negativePrice' with a data with decimal point(double) and casting it into int : " + (int) negativePrice);

            System.out.println("\n------------------------------------------------------------");
            System.out.println("------------------------------------------------------------\n\n");

            int age = 16;
            boolean hasPermission = false;

            boolean isAdult = age >= 18;
            boolean canEnter = isAdult || hasPermission;
            boolean permissionRevoked = !hasPermission;
            boolean canEnterStrict = isAdult && hasPermission;

            System.out.println("isAdult: " + isAdult);
            System.out.println("canEnter: " + canEnter);
            System.out.println("permissionRevoked: " + permissionRevoked);
            System.out.println("canEnterStrict: " + canEnterStrict);


            System.out.println("\n------------------------------------------------------------");
            System.out.println("------------------------------------------------------------\n\n");


            int total = 17;
            int count = 5;
            double average = (double) total / count;
            
            System.out.println("Original Average: 3");
            System.out.println("Average: " + average +"\n");
        }
}

