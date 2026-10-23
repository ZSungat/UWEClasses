public class WorksheetB {

    public static void main(String[] args) {
        
        char grade = 'A';
        char upper = Character.toUpperCase(grade);
        char shifted = (char) (grade - 1);

        System.out.println("Upper: " + upper);
        System.out.println("Is digit: " + Character.isDigit(grade));
        System.out.println("Shifted: " + shifted);

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");

        System.out.println("Attempt 1 - incorrect");
        System.out.println("Attempt 2 - incorrect");
        System.out.println("Attempt 3 - correct.");
        System.out.println("Access granted after 3 attempt(s).\n");

        String word = "  Java  ";
        String trimmed = word.trim();

        System.out.println("Length: " + trimmed.length());
        System.out.println("First char: " + trimmed.charAt(0));
        System.out.println("Upper: " + trimmed.toUpperCase());
        System.out.println("Original unchanged: [" + word + "]");
        System.out.println(trimmed.equalsIgnoreCase("JAVA"));

        System.out.println("\n------------------------------------------------------------");
        System.out.println("------------------------------------------------------------\n\n");

        System.out.println("""
            Actual output:
            Name: ada
            UppercaseBug prints “Name: ada”, unchanged, because toUpperCase() returns a new String rather than 
            modifying name in place, and that return value is discarded since it's never assigned to anything.
            
            The Fix:\n
                String name = "ada";
                name = name.toUpperCase();
                System.out.println("Name: " + name);
                """);

        String name = "ada";
        name = name.toUpperCase();

        System.out.println("Name: " + name);
    }
}