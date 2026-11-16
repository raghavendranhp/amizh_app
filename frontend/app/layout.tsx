import type {Metadata} from "next";
import "@fontsource/inter/400.css";
import "@fontsource/inter/600.css";
import "@fontsource/inter/700.css";
import "@fontsource/noto-sans-tamil/400.css";
import "./globals.css";
export const metadata: Metadata = {title:"AMIZH Academy", description:"TNPSC test series"};
export default function RootLayout({children}: Readonly<{children: React.ReactNode}>) {
  return <html lang="en"><body>{children}</body></html>;
}
