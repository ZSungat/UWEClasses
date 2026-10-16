public class WorksheetB_LibraryAccess {
        public static void main(String[] args) {
        boolean isStudent = false;
        int booksOnLoan = 0;

        boolean canBorrowMore = (isStudent && booksOnLoan < 10)
                             || (!isStudent && booksOnLoan < 5);

        System.out.println("\nStudent: " + isStudent);
        System.out.println("Books on loan: " + booksOnLoan);
        System.out.println("Can borrow more: " + canBorrowMore);

    }
}
