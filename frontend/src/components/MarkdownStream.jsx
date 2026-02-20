import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export const MarkdownStream = ({ content }) => {
  return (
    <div className="markdown-stream">
      <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
    </div>
  );
};
