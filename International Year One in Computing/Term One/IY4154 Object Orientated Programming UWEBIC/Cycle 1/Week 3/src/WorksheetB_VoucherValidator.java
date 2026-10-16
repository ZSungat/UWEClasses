public class WorksheetB_VoucherValidator {
    public static void main(String[] args) {
        int itemsInBasket = 2;
        double basketTotal = 18.50;

        boolean original   = !(itemsInBasket < 3 || basketTotal < 20.00);
        boolean DeMorganLaw = itemsInBasket >= 3 && basketTotal >= 20.00;

        System.out.println("\nOriginal:   " + original);
        System.out.println("Re-Written with De Morgan's law: " + DeMorganLaw);
        System.out.println("Agree: " + (original == DeMorganLaw));
    }
}