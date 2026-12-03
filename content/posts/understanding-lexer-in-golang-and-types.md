---
title: Understanding Lexer in Golang and Types
date: '2024-09-05'
description: A look at how a lexer reads a Go program and how types shape its data.
tags:
- Go
- Types
draft: false
cover_image: /assets/posts/understanding-lexer-in-golang-and-types-3468525c.webp
original_url: https://lavishblog.hashnode.dev/understanding-lexer-in-golang-and-types
---

In the world of programming, a lexer plays a crucial role in compilation or interpretation. But before that I want to bring your attention to the program which we have written in the [previous blog](https://lavishblog.hashnode.dev/installing-the-go-on-windows-11-and-running-your-first-hello-world-program) .

So as you might have already noticed that there are some places where you can put semicolon you are allowed to do so but in some places you should not be putting up the semicolon like before parenthesis.

And there is a place where you can put up the semicolon

```go
func main(){
fmt.Println("Hello world");
}
```

but as soon as I save this file the semicolon automatically removed it automatically removes my semicolon but there are some places where it is not automatically going to remove it for example the for loop a special syntax of if loop so what is going on and how is it removing it and still the code is working fine now the actual answer is that you should be putting up semicolon at every single place but eventually team realized that there are some places where you shouldn't be putting up so that lexer can come in.

# What is Lexer?

A lexer, which is also sometimes referred to as a scanner, reads a source program and converts the input into what is known as a token stream. These tokens can represent keywords, operators, identifiers, literals, and more. The process of converting the input text into tokens is called lexical analysis.

# Why Lexer?

When you write a program, it's just a bunch of text to the computer. The lexer’s job is to take that text and break it into smaller, understandable pieces called tokens. These tokens are like the building blocks of the code (such as keywords, variables, numbers, and operators).

# Types in Golang

Golang, is a statically typed language, meaning variables must have a defined type. The type system in Go is robust, providing various options for storing different kinds of data.

## What Are Types in Go?

Sometimes types even define that you are going to make a thing a public or the private itself the first initial capital letter usually is going to provide the idea that whether the thing is actually public or private.

Almost everything in the Golang is a type just like in the Javascript everything is almost like an object.

**For example:**

Here you can see that in the `fmt.Println` the **p** is capital allowing that wherever this module was written this print line function was exported publicly so that anybody can use it. There are definitely some inbuilt function or internal functions that might be helping this print line to print that but they are not exported.

In Golang type can be broadly categorized into **basic types** and **composite types**.

### 1\. Basic types:

![](/assets/posts/understanding-lexer-in-golang-and-types-3df76d16.webp)

1. #### **String Type**
    
    Strings in Go are sequences of characters enclosed in double quotes. They are immutable, meaning once defined, they cannot be changed.
    
    **For example** : `var message string = "Hello, Go!"`
    
2. #### **Boolean Type**
    
    The `bool` type is used to represent truth values, `true` or `false`.
    
    **For example**: `var isGoFun bool = true`
    
3. **Integers**: Used to represent whole numbers (positive, negative, or zero).
    
    * Signed integers: `int8`, `int16`, `int32`, `int64`, and `int` (platform-specific).
        
    * Unsigned integers: `uint8`, `uint16`, `uint32`, `uint64`, and `uint` (non-negative).
        
    
    **For example:** `var a int = 100 // signed integer`
    
    `var b uint = 50 // unsigned integer`
    
4. **Floating-Point Numbers**: Used to represent numbers with decimal points.
    
    * `float32` and `float64`.
        
    
    **For example:** `var c float32 = 3.14`
    
    `var d float64 = 2.71828`
    
5. **Complex Numbers**: Go also supports complex numbers with real and imaginary parts.
    
    * `complex64` (using two `float32` values) and `complex128` (using two `float64` values).
        
    
    **For example:** `var e complex64 = 1 + 2i`
    

### 2\. Composite Types

![](/assets/posts/understanding-lexer-in-golang-and-types-372e0cf1.webp)

1. #### **Arrays**
    
    An array is a fixed-length sequence of elements of the same type. Once defined, its size cannot change.
    
2. #### **Slices**
    
    A slice is a more flexible, dynamic version of an array. It can grow and shrink as needed.
    
3. #### **Maps**
    
    A map is a collection of key-value pairs, where each key is unique, and you can use it to look up values.
    
4. #### **Structs**
    
    A struct is a composite type that groups together fields, which can be of different types. Structs are useful for creating custom types that represent more complex data structures.
    
5. #### **Pointers**
    
    Pointers store the memory address of another variable. In Go, pointers are denoted by the `*` symbol.
    
6. #### **Functions as Types**
    
    In Go, functions can also be assigned to variables and passed around as types, making Go a functional programming-friendly language.
    

# Conclusion

In this blog, we explored two fundamental aspects of the Go programming language: how the lexer works and the various types available in Go. Understanding these two elements is crucial for anyone working with Go, whether you're building simple scripts or large-scale applications.

If you find this worth reading then do like and comment with your thoughts on the points discussed above.

Make sure to follow me ❤️😊 :

[Twitter](https://x.com/lavishpal408?t=G79kqLmVAx5nk6wNJkmMeQ&s=09) and [LinkedIn](http://linkedin.com/in/lavish-pal-678165220)
