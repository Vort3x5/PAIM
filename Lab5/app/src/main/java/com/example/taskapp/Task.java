package com.example.taskapp;

public class Task {
    private String title;
    private String description;
    private String deadline;
    private int status;

    public Task(String title, String description, String deadline, int status) {
        this.title = title;
        this.description = description;
        this.deadline = deadline;
        this.status = status;
    }

    public String getTitle() { return title; }
    public String getDescription() { return description; }
    public String getDeadline() { return deadline; }
    public int getStatus() { return status; }
    public void setStatus(int status) { this.status = status; }
}
