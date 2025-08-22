export interface TaskCreate {
  title: string;
  description: string;
  complete: boolean;
}

export interface Task extends TaskCreate {
    id: number;
}

export interface TaskUpdate {
  title?: string;
  description?: string;
  complete?: boolean;
}