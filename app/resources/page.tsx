export default function Resources() {
  return (
    <main className="mx-auto max-w-2xl p-4">
      <h1 className="mb-4 text-2xl font-bold">Study Resources</h1>

    <h2 className="underline text-3xl mb-4">PDF Files</h2>
      <ul className="space-y-2">
        <li><a href="/resources/CHAPTER 1 - A REVIEW OF BASIC ALGEBRA.pdf" download className="underline">Math- CH-1 -- A REVIEW OF BASIC ALGEBRA (PDF)</a></li>
        <li><a href="/resources/CHAPTER 2 - SYSTEMS OF EQUATIONS.pdf" download className="underline">Math- CH-2 -- SYSTEMS OF EQUATIONS (PDF)</a></li>
      </ul>
    <br></br>
    <h2 className="underline text-3xl mb-4">PPTX Files</h2>
      <ul className="space-y-2">
        <li><a href="/resources/CHAPTER 3.pptx" download className="underline">CS- CH-3 -- Introduction to CS (PPTX)</a></li>
        <li><a href="/resources/Chapter 2 - Organizational Environment.pptx" download className="underline">Business- CH-2 -- Organizational Environment (PPTX)</a></li>
      </ul>
    </main>
  );
}