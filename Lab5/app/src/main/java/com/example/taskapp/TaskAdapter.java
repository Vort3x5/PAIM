package com.example.taskapp;

import android.content.Context;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ArrayAdapter;
import android.widget.ImageView;
import android.widget.TextView;
import java.util.List;

public class TaskAdapter extends ArrayAdapter<Task> {
    public TaskAdapter(Context context, List<Task> tasks) {
        super(context, 0, tasks);
    }

    @Override
    public View getView(int position, View convertView, ViewGroup parent) {
        if (convertView == null) {
            convertView = LayoutInflater.from(getContext()).inflate(R.layout.list_item, parent, false);
        }

        Task task = getItem(position);
        ImageView imgStatus = convertView.findViewById(R.id.imgStatus);
        TextView tvTitle = convertView.findViewById(R.id.tvTitle);
        TextView tvDeadline = convertView.findViewById(R.id.tvDeadline);

        tvTitle.setText(task.getTitle());
        tvDeadline.setText(task.getDeadline());

        switch (task.getStatus()) {
            case 0: imgStatus.setImageResource(R.drawable.status_undone); break;
            case 1: imgStatus.setImageResource(R.drawable.status_done); break;
            case 2: imgStatus.setImageResource(R.drawable.status_overdue); break;
        }

        return convertView;
    }
}
