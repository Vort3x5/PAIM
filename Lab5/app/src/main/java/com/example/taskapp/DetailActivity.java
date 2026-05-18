package com.example.taskapp;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public class DetailActivity extends AppCompatActivity {
    private int currentStatus;
    private int position;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_detail);

        Intent intent = getIntent();
        position = intent.getIntExtra("position", -1);
        String title = intent.getStringExtra("title");
        String desc = intent.getStringExtra("description");
        String deadline = intent.getStringExtra("deadline");
        currentStatus = intent.getIntExtra("status", 0);

        SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm", Locale.getDefault());
        try {
            Date deadlineDate = sdf.parse(deadline);
            if (deadlineDate != null && deadlineDate.before(new Date()) && currentStatus == 0) {
                currentStatus = 2; 
            }
        } catch (ParseException e) {
            e.printStackTrace();
        }

        ImageView imgStatus = findViewById(R.id.imgDetailStatus);
        TextView tvTitle = findViewById(R.id.tvDetailTitle);
        TextView tvDesc = findViewById(R.id.tvDetailDesc);
        TextView tvDeadline = findViewById(R.id.tvDetailDeadline);
        Button btnDone = findViewById(R.id.btnDone);
        Button btnUndone = findViewById(R.id.btnUndone);

        tvTitle.setText(title);
        tvDesc.setText(desc);
        tvDeadline.setText(deadline);
        updateStatusIcon(imgStatus);

        if (currentStatus == 2) {
            btnDone.setEnabled(false);
            btnUndone.setEnabled(false);
        }

        btnDone.setOnClickListener(v -> {
            currentStatus = 1;
            updateStatusIcon(imgStatus);
            finishWithResult();
        });

        btnUndone.setOnClickListener(v -> {
            currentStatus = 0;
            updateStatusIcon(imgStatus);
            finishWithResult();
        });
    }

    private void updateStatusIcon(ImageView img) {
        switch (currentStatus) {
            case 0: img.setImageResource(R.drawable.status_undone); break;
            case 1: img.setImageResource(R.drawable.status_done); break;
            case 2: img.setImageResource(R.drawable.status_overdue); break;
        }
    }

    private void finishWithResult() {
        Intent returnIntent = new Intent();
        returnIntent.putExtra("position", position);
        returnIntent.putExtra("status", currentStatus);
        setResult(RESULT_OK, returnIntent);
        finish();
    }
    
    @Override
    public void onBackPressed() {
        finishWithResult();
        super.onBackPressed();
    }
}
