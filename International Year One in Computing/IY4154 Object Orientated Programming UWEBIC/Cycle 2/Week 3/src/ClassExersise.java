public class ClassExersise {
    public static void main(String[] args) {
        BankAccount accountNumber = new BankAccount();
        accountNumber.setBalance(100.0);
        System.out.println(accountNumber.getBalance());
    }
}


class BankAccount {
    public String accountNumber;
    private double balance;

    public double getBalance()
    { 
        return balance; 
    }
    public void setBalance(double newBalance) 
    {
        if (newBalance >= 0) balance = newBalance;
    }

}