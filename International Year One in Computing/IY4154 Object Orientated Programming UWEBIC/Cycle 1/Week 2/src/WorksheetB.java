import java.util.Scanner;

public class WorksheetB {
        public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("\nEnter your favourite number: ");
        int favNumber = input.nextInt();

        System.out.println("Your favourite number is " + favNumber);

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");


        System.out.println("Name: []");

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");



        System.out.print("Enter number of visits this year: ");
        int visits = input.nextInt();
        input.nextLine();

        System.out.print("Enter your membership tier (Gold/Silver/None): ");
        String tier = input.nextLine();

        boolean isGold = tier.equals("Gold");
        boolean qualifiesForReward = isGold || visits >= 10;

        System.out.println("Qualifies for reward: " + qualifiesForReward);
    }
}
