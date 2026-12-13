import { useEffect, useState, type FormEvent } from "react";
import { createRoot } from "react-dom/client";
import { request, type Task, type User } from "./api";
import { setupTelegram, telegram } from "./telegram";
import "./style.css";

const samples: Task[] = [
  { id: 1, title: "Explore your new workspace", completed: true, created_at: "" },
  { id: 2, title: "Make something people love", completed: false, created_at: "" },
  { id: 3, title: "Ship the first version", completed: false, created_at: "" },
];
function App() {
  const preview = !telegram()?.initData;
  const [user, setUser] = useState<User | null>(null);
  const [tasks, setTasks] = useState<Task[]>(preview ? samples : []);
  const [loading, setLoading] = useState(!preview);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  const [filter, setFilter] = useState<"all" | "active" | "done">("all");
  const [more, setMore] = useState(false);
  const completed = tasks.filter(task => task.completed).length;

  useEffect(setupTelegram, []);
  useEffect(() => {
    if (preview) return;
    let active = true;
    Promise.all([request<User>("/me"), request<Task[]>("/tasks?limit=50")])
      .then(([profile, list]) => {
        if (active) { setUser(profile); setTasks(list); setMore(list.length === 50); }
      })
      .catch(error => { if (active) setError(error.message); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, [preview]);

  async function mutate(action: () => Promise<void>) {
    setBusy(true); setError("");
    try { await action(); }
    catch (error) { setError(error instanceof Error ? error.message : "Something went wrong."); }
    finally { setBusy(false); }
  }
  async function add(event: FormEvent) {
    event.preventDefault();
    if (!title.trim() || preview || busy) return;
    await mutate(async () => {
      const task = await request<Task>("/tasks", {
        method: "POST", body: JSON.stringify({ title: title.trim() }),
      });
      setTasks(current => [task, ...current]); setTitle(""); setFilter("all");
    });
  }
  function toggle(task: Task) {
    void mutate(async () => {
      const updated = await request<Task>("/tasks/" + task.id, {
        method: "PATCH", body: JSON.stringify({ completed: !task.completed }),
      });
      setTasks(current => current.map(item => item.id === updated.id ? updated : item));
    });
  }
  function remove(task: Task) {
    if (!window.confirm("Delete this task?")) return;
    void mutate(async () => {
      await request<void>("/tasks/" + task.id, { method: "DELETE" });
      setTasks(current => current.filter(item => item.id !== task.id));
    });
  }
  const visible = tasks.filter(task =>
    filter === "all" || (filter === "done" ? task.completed : !task.completed));
  return <main className="workspace">
    <header className="topbar">
      <a className="brand" href="/" aria-label="Workspace home"><span className="brand-icon">w.</span>workspace</a>
      <span className="avatar" aria-label="Your profile">{(user?.first_name ?? "You").slice(0, 1).toUpperCase()}</span>
    </header>
    <section className="intro">
      <p className="eyebrow"><span className="status-dot" /> YOUR PERSONAL SPACE</p>
      <h1>A little focus.<br /><span>A lot of possibility.</span></h1>
      <p className="subtitle">{user ? "Welcome, " + user.first_name + ". " : ""}Make room for what matters, one task at a time.</p>
    </section>
    {preview && <aside className="notice">You’re viewing a preview. Open this app from its Telegram bot to save your own tasks.</aside>}
    <section className="progress-card" aria-label="Progress">
      <div><p className="eyebrow">SMALL STEPS, REAL PROGRESS</p><h2>{completed}<span> / {tasks.length}</span> <small>completed</small></h2></div>
      <div className="progress-track" role="progressbar" aria-label="Completed tasks" aria-valuenow={completed} aria-valuemin={0} aria-valuemax={tasks.length || 1}><div style={{ width: (tasks.length ? completed / tasks.length * 100 : 0) + "%" }} /></div>
    </section>
    <section className="task-section" aria-labelledby="tasks-heading">
      <div className="section-heading"><h2 id="tasks-heading">Your tasks <span>{tasks.length}</span></h2><span className="private-label">Only you</span></div>
      <form onSubmit={add} className="add-form">
        <label htmlFor="new-task" className="sr-only">New task</label>
        <input id="new-task" maxLength={200} value={title} onChange={event => setTitle(event.target.value)} placeholder="What’s on your mind?" disabled={preview || busy || loading} autoComplete="off" />
        <button type="submit" aria-label="Add task" disabled={preview || busy || loading || !title.trim()}>+</button>
      </form>
      {error && <div role="alert" className="error">{error}<button onClick={() => window.location.reload()}>Reload</button></div>}
      <nav className="filters" aria-label="Filter tasks">{(["all", "active", "done"] as const).map(value =>
        <button key={value} aria-pressed={filter === value} onClick={() => setFilter(value)}>{value === "all" ? "All tasks" : value === "active" ? "In progress" : "Completed"}</button>
      )}</nav>
      {loading ? <p role="status" className="empty">Loading your workspace…</p> :
        visible.length ? <ul className="task-list">{visible.map(task => <li key={task.id} className={task.completed ? "done" : ""}>
          <button className="check" role="checkbox" aria-checked={task.completed} aria-label={"Mark " + task.title + (task.completed ? " incomplete" : " complete")} disabled={preview || busy} onClick={() => toggle(task)}>{task.completed ? "✓" : ""}</button>
          <span className="task-title">{task.title}</span>
          <button className="delete" aria-label={"Delete " + task.title} disabled={preview || busy} onClick={() => remove(task)}>×</button>
        </li>)}</ul> : <div className="empty"><span>✦</span><h3>{filter === "all" ? "A fresh start." : "Nothing here yet."}</h3><p>{filter === "all" ? "Add your first task. Small is a good place to begin." : "Your tasks will appear here."}</p></div>}
      {more && !preview && <button className="load-more" disabled={busy} onClick={() => void mutate(async () => {
        const list = await request<Task[]>("/tasks?limit=50&offset=" + tasks.length);
        setTasks(current => [...current, ...list]); setMore(list.length === 50);
      })}>Load more tasks</button>}
    </section>
    <footer><span className="footer-mark">✦</span> Built for your next idea.<span>Aiogram + Telegram Mini Apps</span></footer>
  </main>;
}
createRoot(document.getElementById("root")!).render(<App />);
