"use client";
import {Button} from "../components/ui/button";
export default function ErrorPage({reset}:{reset:()=>void}){
  return <main className="wrap"><section className="card stack"><h1>Page unavailable</h1><p role="alert">The service could not be reached.</p><Button onClick={reset}>Try again</Button></section></main>;
}
