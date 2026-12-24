import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="flex items-center justify-between border-b px-8 py-4">
      <Link href="/" className="text-xl font-bold">
        Study Assistant
      </Link>
      <div className="flex gap-6">
        <Link href="/chat">Chat</Link>
        <Link href="/resources">Resources</Link>
      </div>
    </nav>
  );
}