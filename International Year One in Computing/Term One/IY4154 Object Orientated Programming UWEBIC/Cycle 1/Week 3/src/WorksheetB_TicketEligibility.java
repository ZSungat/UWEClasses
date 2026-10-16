public class WorksheetB_TicketEligibility {

        public static void main(String[] args) {
        int age = 15;
        boolean isMember = true;
        boolean eligibleForDiscount = age < 16 && isMember;
        System.out.println("\nEligible for discount: " + eligibleForDiscount);
    }

}
