---
title: Variables in Golang
date: '2024-09-14'
description: How declarations, constants, and type inference work in Go.
tags:
- Go
- Variables
draft: false
cover_image: /assets/posts/variables-in-golang-b39a2065.webp
original_url: https://lavishblog.hashnode.dev/variables-in-golang
---

When developing software, managing data efficiently is key to building robust and maintainable applications. In Go, two fundamental tools for handling data are **variables** and **constants**. Variables provide flexibility, allowing data to change throughout the program. Whether you're dealing with user inputs, API responses, or system configurations, understanding how to correctly use variables is essential for writing clean, efficient, and error-free code.

In this blog, we’ll take a closer look at how to declare and work with variables in Go, exploring their syntax, characteristics, and best practices to help you leverage their full potential in your Go applications.

![Let'S Get Started GIF - Despicable Me Minions Lets Get ...](/assets/posts/variables-in-golang-ad188f69.webp)

# What is a Variable in Go?

![](/assets/posts/variables-in-golang-7aa2a1a8.webp)

* **Type**: This defines the kind of data the variable can hold (e.g., integer, string, float, etc.). The arrow pointing to "type" illustrates that every variable has an associated type.
    
* **Value**: This is the actual data or content stored in the variable. The variable contains this value, and it can change (in the case of non-constant variables).
    
* **Address**: This refers to the memory location where the variable's value is stored. Every variable has a unique address in memory, which allows the system to retrieve its value.
    

# Why we need Variables?

Without variables, programs would be restricted to working with static data, meaning all information or values would be fixed and unchangeable during execution. This significantly limits the program's capabilities since it could only use predefined, hardcoded data. **Variables let us do dynamic things**, such as getting user feedback and re-using the same value again.

# Declaration of Variables?

It's important to first understand zero-values. When you declare a variable without assigning a value, it automatically gets a zero-value based on its type. The zero-value varies depending on the type of variable you’re using.

![](/assets/posts/variables-in-golang-adc514a9.webp)

You can declare variables in various ways depending on the context and scope. The primary methods include using the `var` keyword, shorthand notation with `:=`, and declaring multiple variables simultaneously.

## Long Declaration

The long declaration format is typically used to declare variables with their types explicitly defined. It allows for declaring multiple variables in a single statement.

The name can be anything like Unicode like π, ∑, ∫, but not this: 😮. Its value is a zero-value of an int which is 0.

**Syntax:**

```go
var variableName1 variableType1
var variableName2 variableType2
```

Another way of declare multiple variables of the same type in one line:

```go
var variableName1, variableName2 variableType
```

![](/assets/posts/variables-in-golang-c96b98b6.webp)

## Short Declaration

Short variable declaration in Go, using the `:=` syntax, is a concise and convenient way to declare and initialize variables. This method simplifies the code by eliminating the need to specify variable types explicitly. The type of the variable is inferred from the assigned value.

```go
package main
import "fmt"

func main() {
    
    ageofuniverse := 14000000000  // variableName := value
	
  fmt.Println(numberOfUser)
}
```

### Rules :

1. **Declaration:** The short declaration can only be used inside functions and cannot be used for package-level variables.
    
2. **Shadowing:** If a variable with the same name exists in the outer scope, the short declaration will shadow it within the function.
    

![](/assets/posts/variables-in-golang-005e4ade.webp)

## Multiple Declaration :

You can declare multiple variables in one line, either with the same or different types.

```go
var name, age = "ageofuniverse", 14000 // name is string, age is int
```

![](/assets/posts/variables-in-golang-30cf2cbe.webp)

### Multiple short declaration :

You can use short variable declarations to declare and initialize multiple variables simultaneously within a function. This is a convenient way to handle multiple variables succinctly.

**Example :**

```go
package main

import "fmt"

func main() {
    name, age := "numberofsubscriber", 10

    fmt.Println("Name:", name)
    fmt.Println("Age:", age)
   
}
```

# Which declaration should i prefer?

Choose a long declaration if you don't know the data types of the variables beforehand; otherwise, opt for a short declaration. Use multiple declarations when you want to define several variables together or to enhance code readability, indicating that the variables will be used together.

> 💡 Note that short declarations can't be used outside functions, including the `main` function.

# **How are variables stored?**

In Go, variables are stored in memory depending on their type and scope. Local variables are typically allocated on the stack, which is automatically managed and reclaimed when the function returns, while variables that need to persist beyond their scope are allocated on the heap and managed by Go's garbage collector.

Value types (like integers and structs) are copied when assigned to another variable, whereas reference types (such as slices and maps) only copy the reference, not the data itself. Variables are initialized to zero values if no initial value is provided, and their scope and lifetime dictate where and how long they are accessible in the program.

# **Making a variable accessible to other packages**

This process is known as *exporting*. To define a variable in the package scope, you can only use a long declaration or a multiple declaration. After that, you need to capitalize its first letter.

Let’s understand exporting with the help of example:

![](/assets/posts/variables-in-golang-c2284e94.webp)

![](/assets/posts/variables-in-golang-fabe409f.webp)

# Conclusion :

In this blog, we explored the different ways to declare and use variables in Go, from the traditional `var` keyword with explicit types to the shorthand `:=` notation that leverages type inference. We also covered in Go how variables are stored and about exporting with the suitable examples.

If you find this worth reading then do like and comment with your thoughts on the points discussed above.

Make sure to follow me ❤️😊 :

[Twitter](https://x.com/lavishpal408?t=G79kqLmVAx5nk6wNJkmMeQ&s=09) and [LinkedIn](http://linkedin.com/in/lavish-pal-678165220)
