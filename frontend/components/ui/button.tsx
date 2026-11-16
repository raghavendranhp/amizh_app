import {Slot} from "@radix-ui/react-slot";
import {cva} from "class-variance-authority";
import type {ComponentProps} from "react";

const buttonVariants = cva("inline-flex min-h-11 items-center justify-center rounded-lg px-4 py-2 font-semibold disabled:opacity-50", {
  variants:{variant:{primary:"bg-[#08665f] text-white hover:bg-[#064c47]", secondary:"border border-[#657c79] text-[#064c47] hover:bg-[#e5f4f1]"}},
  defaultVariants:{variant:"primary"}
});

export function Button({asChild, variant, className, ...props}: ComponentProps<"button"> & {asChild?:boolean;variant?:"primary"|"secondary"}) {
  const Component = asChild ? Slot : "button";
  return <Component className={buttonVariants({variant,className})} {...props}/>;
}
