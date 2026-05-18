package com.example.taskapp;

import android.content.Intent;
import android.os.Bundle;
import android.widget.ListView;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.appcompat.app.AppCompatActivity;
import java.util.ArrayList;
import java.util.List;

public class MainActivity extends AppCompatActivity {
    private List<Task> taskList;
    private TaskAdapter adapter;

    private final ActivityResultLauncher<Intent> detailLauncher = registerForActivityResult(
            new ActivityResultContracts.StartActivityForResult(),
            result -> {
                if (result.getResultCode() == RESULT_OK && result.getData() != null) {
                    int pos = result.getData().getIntExtra("position", -1);
                    int newStatus = result.getData().getIntExtra("status", -1);
                    if (pos != -1 && newStatus != -1) {
                        taskList.get(pos).setStatus(newStatus);
                        adapter.notifyDataSetChanged();
                    }
                }
            });

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        taskList = new ArrayList<>();
        taskList.add(new Task("Zrób zakupy", "Kup chleb, mleko, masło", "2026-05-20 18:00", 0));
        taskList.add(new Task("Spacer z psem", "Wyjście do parku", "2026-05-15 08:00", 1));
        taskList.add(new Task("Skończ projekt", "Wysłać kod na repozytorium", "2026-05-10 12:00", 0)); 
        taskList.add(new Task("Wypij herbatę", "Zielona herbata z cytryną", "2026-05-21 16:30", 0));

        ListView listView = findViewById(R.id.listView);
        adapter = new TaskAdapter(this, taskList);
        listView.setAdapter(adapter);

        listView.setOnItemClickListener((parent, view, position, id) -> {
            Task task = taskList.get(position);
            Intent intent = new Intent(MainActivity.this, DetailActivity.class);
            intent.putExtra("position", position);
            intent.putExtra("title", task.getTitle());
            intent.putExtra("description", task.getDescription());
            intent.putExtra("deadline", task.getDeadline());
            intent.putExtra("status", task.getStatus());
            detailLauncher.launch(intent);
        });
    }
}
