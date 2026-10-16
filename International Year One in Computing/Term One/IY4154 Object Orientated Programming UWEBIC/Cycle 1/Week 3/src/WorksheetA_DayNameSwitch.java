public class WorksheetA_DayNameSwitch {
    public static void main(String[] args) {
        int day = 1;
        String name;

        switch (day) {
            case 1:
                name = "Monday";
                break;
            case 2:
                name = "Tuesday";
                break;
            default:
                name = "Unknown";
                break;
        }

        System.out.println("\nDay " + day + " is " + name);
        System.out.println("\nThe issue was there was no 'break' in a switch case 1");
    }
}
