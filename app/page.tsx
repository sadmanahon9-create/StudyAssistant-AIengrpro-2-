import Link from "next/link";
import { MessageCircle, BookOpen } from "lucide-react";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-8 text-center">
      <h1 className="text-3xl font-bold">Study Assistant</h1>
      <p className="mb-8">Ask questions about your INTI lecture notes.</p>

      <div className="grid gap-4 sm:grid-cols-2 max-w-xl">
        <Link
          href="/chat"
          className="flex flex-col items-center gap-2 rounded-xl border p-8 hover:bg-gray-100 dark:hover:bg-gray-800"
        >
          <MessageCircle size={48} />
          <span className="font-semibold">Chat with Assistant</span>
        </Link>

        <Link
          href="/resources"
          className="flex flex-col items-center gap-2 rounded-xl border p-8 hover:bg-gray-100 dark:hover:bg-gray-800"
        >
          <BookOpen size={48} />
          <span className="font-semibold">Study Resources</span>
        </Link>
      </div>
    </main>
  );
}