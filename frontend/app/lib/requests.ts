import axios from "axios";
import type { Task, TaskCreate, TaskUpdate } from "@/app/types";

const api = axios.create({
    baseURL: process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000",
});

export async function getTasks(): Promise<Task[]> {
    const { data } = await api.get<Task[]>("/task/all");
    return data;
}

export async function createTask(taskObj: TaskCreate): Promise<Task> {
    const { data } = await api.post<Task>("/task", taskObj);
    return data;
}

export async function updateTask(taskId: number, taskObj: TaskUpdate): Promise<Task> {
    const { data } = await api.patch<Task>(`/task/${taskId}`, taskObj);
    return data;
}

export async function deleteTask(taskId: number): Promise<number> {
    try {
        const response = await api.delete(`/task/${taskId}`);
        return response.status;
    } catch (error: unknown) {
        throw error;
    }
}
