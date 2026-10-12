import java.util.Scanner;

public class ConvertSwitch {
    public static void main(String[] args) {
      Scanner UserInput = new Scanner(System.in);
      System.out.println("Enter a Number Day:");
      int day = UserInput.nextInt();

      switch (day) {
        case 1 -> System.out.println("Monday");
        case 2 -> System.out.println("Tuesday");
        case 3 -> System.out.println("Wednesday");
        default -> System.out.println("Unknown");
      }
    }
}