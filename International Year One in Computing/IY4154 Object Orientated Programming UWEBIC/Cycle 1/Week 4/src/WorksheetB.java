public class WorksheetB {

    public static void main(String[] args) {
        for (int x = 1; x <= 3; x++) {
            for (int y = 1; y <= 3; y++) 
            {
                System.out.print(x * y + " ");
            }
            System.out.println();
        }

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");

        System.out.println("Attempt 1 - incorrect");
        System.out.println("Attempt 2 - incorrect");
        System.out.println("Attempt 3 - correct.");
        System.out.println("Access granted after 3 attempt(s).\n");

        int attempts = 0;
        int maxAttempts = 3;
        boolean correct = false;

        do {
            attempts++;
            correct = (attempts == 3);
            if (correct) {
                System.out.println("Attempt " + attempts + " - correct");
            } else {
                System.out.println("Attempt " + attempts + " - incorrect");
            }
        } while (!correct && attempts < maxAttempts);

        if (correct) {
            System.out.println("Access granted after " + attempts + " attempt(s).");
        } else {
            System.out.println("Access denied - too many attempts.");
        }

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");


        System.out.println("Added 0, running total: 0");
        System.out.println("Added 1, running total: 1");
        System.out.println("Added 2, running total: 3");
        System.out.println("Final total: 3.\n");


        int total = 0;
        for (int i = -3; i <= 3; i++) {
            if (i < 0) {
                continue;
            }
            if (i == 3) {
                break;
            }
            total += i;
            System.out.println("Added " + i + ", running total: " + total);
        }
        System.out.println("Final total: " + total);

    }
}