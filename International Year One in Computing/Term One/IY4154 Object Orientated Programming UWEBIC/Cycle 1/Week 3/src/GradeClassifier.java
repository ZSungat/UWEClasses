import java.util.Scanner;

public class GradeClassifier {
   public static void main(String[] var0) {
      Scanner var1 = new Scanner(System.in);
      System.out.println("Enter Numeric Number");
      int var2 = var1.nextInt();
      
      if (var2 >= 70) {
         System.out.println("You are the First");
      } else if (var2 >= 60 && var2 <= 69) {
         System.out.println("You are the 2:1");
      } else if (var2 >= 50 && var2 <= 59) {
         System.out.println("You are the 2:2");
      } else if (var2 >= 40 && var2 <= 49) {
         System.out.println("You are the 3rd");
      } else {
         System.out.println("You are Failed");
      }

   }
}
