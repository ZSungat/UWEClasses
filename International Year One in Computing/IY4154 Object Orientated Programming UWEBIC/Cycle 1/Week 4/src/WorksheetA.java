public class WorksheetA {
    public static void main(String[] args) {
        int n = 3;
        while (n > 0) {
            System.out.println(n);
            n = n - 1;
        }
        System.out.println("Blastoff!");

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");

        int total = 0;
        int count = 0;
        for (int i = 2; i <= 100; i += 2) {
            total += i;
            count++;
        }
        double average = (double) total / count;

        System.out.println("Total: " + total);
        System.out.println("Count: " + count);
        System.out.println("Average: " + average);


        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");


        int totalTickets = 10;
        for (int i = 1; i <= totalTickets; i++) {
            System.out.println("Ticket #" + i);
        }
    }
}