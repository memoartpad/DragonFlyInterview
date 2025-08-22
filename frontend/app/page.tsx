"use client";

import { useState, useEffect } from "react";
import { TaskCreate, Task } from "@/app/types";
import { getTasks, createTask, updateTask, deleteTask } from "./lib/requests";

const TaskManager = () => {
  const [tasksList, setTasksList] = useState<Task[]>([]);
  const [task, setTask] = useState<TaskCreate>({
    title: "",
    description: "",
    complete: false,
  });
  const [loading, setLoading] = useState(false);

  // Get tasks from backend
  const fetchTasks = async () => {
    try {
      const res = await getTasks();
      setTasksList(res);
    } catch (err: unknown) {
      console.error(err);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, []);


  const handleCreate = async () => {
    if (!task.title || !task.description) return;
    setLoading(true);
    try {
      const newTask = await createTask(task);
      setTasksList((prev) => [...prev, newTask]);
      setTask({ title: "", description: "", complete: false });
    } catch (err: unknown) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const completeHandler = async (task: Task) => {
    try {
      task.complete = !task.complete
      const updatedTask = await updateTask(task.id, task);
      setTasksList((prev: Task[]) => prev.map((t: Task) => (t.id === task.id ? updatedTask : t)));
    } catch (err: unknown) {
      console.error(err);
    }
  };

  const handleDelete = async (id: number) => {
    try {
      const statusCode = await deleteTask(id);
      if (statusCode !== 200) throw new Error("Failed to delete task");
      setTasksList((prev) => prev.filter((t) => t.id !== id));
    } catch (err: unknown) {
      console.error(err);
    }
  };

  return (
    <div className="max-w-lg mx-auto p-4 space-y-6">
      <div className="p-4 border rounded shadow space-y-3">
        <h2 className="text-lg font-bold">Create Task</h2>

        <input
          type="text"
          name="title"
          placeholder="Title"
          value={task.title}
          onChange={(e) => setTask({ ...task, "title": e.target.value })}
          className="w-full border p-2 rounded"
        />

        <textarea
          name="description"
          placeholder="Description"
          value={task.description}
          onChange={(e) => setTask({ ...task, "description": e.target.value })}
          className="w-full border p-2 rounded"
        />

        <div className="flex items-center gap-2">
          <input
            type="checkbox"
            name="complete"
            checked={task.complete}
            onChange={(e) => setTask({ ...task, "complete": e.target.checked })}
          />
          <label>Complete</label>
        </div>

        <button
          onClick={handleCreate}
          disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded disabled:opacity-50"
        >
          {loading ? "Creating..." : "Create Task"}
        </button>
      </div>

      <div className="space-y-2">
        <h2 className="text-lg font-bold">Tasks</h2>
        {tasksList.length === 0 && <p>No tasks yet</p>}
        {tasksList.map((item) => (
          <div
            key={item.id}
            className="p-3 border rounded flex justify-between items-center"
          >
            <div>
              <h3 className={`font-semibold ${item.complete ? "line-through" : ""}`}>
                {item.title}
              </h3>
              <p>{item.description}</p>
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => completeHandler(item)}
                className={`px-2 py-1 text-white rounded cursor-pointer ${item.complete ? "bg-green-500" : "bg-yellow-500"
                  }`}
              >
                {item.complete ? "Complete" : "In progress"}
              </button>
              <button
                onClick={() => handleDelete(item.id)}
                className="px-2 py-1 bg-red-500 text-white rounded"
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default TaskManager;