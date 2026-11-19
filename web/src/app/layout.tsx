import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ShadeSignal | Arizona Heat & Canopy Explorer",
  description:
    "Explore Arizona census tracts through public data on summer surface heat, tree canopy, and social vulnerability. A transparent screening tool for further investigation.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className="h-full antialiased">
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
