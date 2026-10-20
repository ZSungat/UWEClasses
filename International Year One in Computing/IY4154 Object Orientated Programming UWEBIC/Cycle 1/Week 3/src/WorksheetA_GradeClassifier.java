public class WorksheetA_GradeClassifier {
    public static void main(String[] args) {
        int mark = 63;                 
        String classification;

        // Order matters: checked top-down, first true condition wins.
        // Each test only has a lower bound, so highest must come first.
        if (mark >= 70) {               // 70 and above
            classification = "First";
        } else if (mark >= 60) {        // 60-69
            classification = "2:1";
        } else if (mark >= 50) {        // 50-59
            classification = "2:2";
        } else if (mark >= 40) {        // 40-49
            classification = "Third";
        } else {                        // 39 and below
            classification = "Fail";
        }

        System.out.println("\nMark: " + mark);
        System.out.println("Classification: " + classification);
    }
}
