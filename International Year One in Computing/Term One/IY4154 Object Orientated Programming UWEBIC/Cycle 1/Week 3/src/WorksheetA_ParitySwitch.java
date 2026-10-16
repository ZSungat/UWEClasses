public class WorksheetA_ParitySwitch {
    public static void main(String[] args) {
        int number = -2;
        
        if (number > 0 && number % 2 == 0) {
            System.out.println(number + "\n is even");
        } else if (number > 0 && number % 2 != 0) {
            System.out.println(number + "\n is odd");
        }
    }
}