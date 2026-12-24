export type Resource = {
  id: number;
  title: string;
  type: "pptx" | "docx";
  file: string;
};

export const resources: Resource[] = [
  { id: 1, title: "Chapter 1 Slides", type: "pptx", file: "/resources/chapter1.pptx" },
  { id: 2, title: "Chapter 1 Notes", type: "docx", file: "/resources/chapter1.docx" },
];