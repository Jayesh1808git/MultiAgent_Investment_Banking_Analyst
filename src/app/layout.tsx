import type { ReactNode } from "react";
import "@/app/global.css";
import { Providers } from "@/lib/provider";


export const metadata = {
  title: "AI Investment Banking",
  description:
    "Upload financial PDFs and ask investment banking questions using a multi-agent backend.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-bg-base text-text-primary">
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
