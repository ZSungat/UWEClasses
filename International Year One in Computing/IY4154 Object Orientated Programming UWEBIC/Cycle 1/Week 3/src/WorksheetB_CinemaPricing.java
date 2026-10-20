public class WorksheetB_CinemaPricing {
    public static void main(String[] args) {
        int age = 67;
        boolean isWeekend = false;
        double price;

        if (age < 5)               price = 0.00;
        if (age < 16 && isWeekend) price = 6.50;    else price = 5.00;
        if (age < 65 && isWeekend) price = 11.00;   else price = 9.00;
        if (isWeekend)             price= 7.50;     else price = 6.00;

        System.out.println("\nAge: " + age);
        System.out.println("Weekend: " + isWeekend);
        System.out.println("Ticket price: £" + price);
    }
}