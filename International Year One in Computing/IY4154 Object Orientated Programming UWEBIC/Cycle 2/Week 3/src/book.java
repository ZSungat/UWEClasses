class Book {
    private String title;
    private String author;
    private double price;
    private boolean available;
 
    public Book(String title, String author, double price) {
        this.title = title;
        this.author = author;
        this.price = price;
        this.available = true;
    }
 
    public String getTitle() {
        return title;
    }
 
    public String getAuthor() {
        return author;
    }
 
    public double getPrice() {
        return price;
    }
 
    public boolean isAvailable() {
        return available;
    }
 
    public void setAvailable(boolean available) {
        this.available = available;
    }
}