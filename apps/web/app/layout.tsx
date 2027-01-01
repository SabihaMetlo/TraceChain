import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: { default: "TraceChain", template: "%s | TraceChain" },
  description: "Farm-to-shop traceability for agriculture.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
