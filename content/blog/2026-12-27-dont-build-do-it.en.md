+++
date = 2026-12-27
description = "Every language's tool knows only its own little world. A project needs one correct dependency graph that covers checks, packaging and deployment, and one build that runs the same everywhere."
slug = "dont-build-do-it"
title = "Don't Build It, Do It: Why Your Build System Should Know About Everything"

[taxonomies]
tags = ["programming", "technology", "opinion"]
+++

*Why your build system should know about everything.*

The software industry disregards the build. We argue endlessly about languages, frameworks and architecture, and then we ship the result with a pile of scripts that nobody fully understands.

Most programmers do not know how to write a correct build. Show them Bazel or Buck2 and they see needless complexity, because they have never understood the problem those systems solve. Ask why a build should compare checksums instead of timestamps, or what happens when a dependency is not declared, and you will mostly get a blank stare. These are not exotic topics. They are the foundation of the thing that produces everything we ship.

When it comes to the build, the people in this industry are idiots. Lazy idiots. They trust the tool vendors to handle it for them, and they never ask what happens when the vendor's tool runs out of answers.

## The one-language fantasy

Trusting the vendor works as long as your project is simple and written in one language. Cargo knows Rust. Maven knows Java. npm knows JavaScript. Stay inside the fence and life is good.

Real projects do not stay inside the fence. A real project has five languages and seven tools. A Python script generates a C header. The C code becomes a library. A Rust program links against the library. The documentation includes the output of the Rust program. Now change the Python script. Who knows that the documentation is out of date?

Nobody. Each tool knows its own little world and is blind to the rest. So the movement between the tools is done by people, running the right scripts, in the right order, at the right time. That is abhorrent, and it is as error prone as it sounds. We are programmers. Automating exactly this kind of work is our whole profession, and we do it by hand for ourselves.

## One graph, and it must be correct

A project needs one dependency graph. Not one per language. One, covering every source file, every tool and every product, no matter which language made it.

The emphasis is on correct. If the graph is missing a dependency, you ship something stale and nobody tells you. If it contains a dependency that is not real, you rebuild for nothing.

This is also where speed comes from. A build system may skip a step only if it is certain that nothing the step depends on has changed. It may run two steps in parallel only if it is certain that neither needs the other. Certainty comes from a correct graph. People who type `make clean` "just in case" are telling you that they do not trust theirs.

The tools belong in the graph too. If you upgrade the compiler or the linter, everything it touched is out of date, even though not one line of your source has changed.

The reward for getting this right is that you can cache everything. If no input to a step has changed, nobody has to run it again: not you, not the cloud, not the colleague sitting next to you. With a wrong graph, the same cache will hand you stale results with a straight face.

## The graph does not end at the compiler

Say I write a Rust library. The compiler finishes, and the language's build tool considers the job mostly done. But the library has to be packaged. The package has to be signed. The signed package has to be uploaded to a repository. Each of these steps depends on the one before it. They are dependencies like any other.

In most projects those steps live in a CI script, which is a list of commands. A list does not know what is stale. It is half of your dependency graph, written down in a form that has forgotten the dependencies.

Here is the guarantee I want, and it is the heart of the matter:

**Nothing is ever uploaded if anything it depends on is out of date.**

Not unlikely. Not against the rules. Impossible.

## Do everything

Once you have such a graph, there is no reason to stop at producing files. Syntax checking, linting, spell checking, HTML validation, JavaScript minification, project conventions, deployment: all of it belongs in there.

A check is just another node in the graph. Spell checking a document depends on the document and on the dictionary. If neither has changed, there is nothing to do. If the dictionary has changed, every document is checked again, as it should be. And if a check fails, whatever depends on it does not ship.

Project conventions are the best example. Most teams keep them in a document that nobody reads. If the build does not check it, it is not a convention. It is a wish.

So stop thinking of "build" as "compile". That is the traditional view: source code goes in, a binary comes out, and everything else is somebody else's business. No. Compiling is one step among many, and some projects do not compile anything at all. To build is to do whatever the project needs in order to run. Maybe the word itself is the problem, and a better name would be "do it". Whatever the project needs done, do it.

## Do not trust, isolate

How do you know that the graph is correct? People forget to declare dependencies. The step works anyway, because the missing file happens to be lying around on their machine. Then it fails on another machine or, worse, it succeeds with the wrong file.

The answer is isolation. A good build system runs each step of the graph in its own closed environment, containing what the step declared and nothing else. Use something without declaring it, and the step fails, right there, on your own machine.

Now the graph is no longer a promise made by a programmer. It is something the build system enforces. A forgotten dependency is not a surprise on release day but an error message that you fix in a minute.

## Distribution becomes easy

Once the graph is correct and every step is isolated, it hardly matters where a step runs. The build system can send the inputs to another machine, run the step there and bring back the result. Steps that do not depend on each other can run on a hundred machines at the same time.

People think of distributed builds as a dark art, reserved for giant companies. The hard part was never the network. The hard part is knowing what each step really depends on, and if your graph is correct, you have already done it.

## Ask it why

A build system that knows everything should also be able to explain itself. Why was this file rebuilt? What will be affected if I change that one? Which products depend on this library?

With one correct graph, these are simple questions with exact answers. With a pile of scripts, the answer is to find the person who wrote them and hope that they still work here.

## The IDE betrayal

Then there are the development environments, which have betrayed programming. People use them as build tools, and as build tools they are terrible.

They are seductive, I admit. Ask for a new Python project and you get one, virtual environment and all. What you do not get is a build that runs without the IDE: in a Docker container, in the cloud, in your CI/CD pipeline. But that one is your true build system. It is the one that decides what your users receive.

So now you have two. One in the editor, one in the pipeline, with different versions, different flags and different opinions. They drift apart, and you discover it when the pipeline fails on something your editor never mentioned.

I do not want two build systems. I want one, and I want it to behave the same on my laptop, inside a container and in the cloud. Every warning I see in my development environment should be exactly the warning I get when I run the build headless. The IDE is welcome to display the results nicely. It is not welcome to have its own.

## Take the build seriously

None of this is impossible. The ideas are old and well understood: declare your dependencies completely, compare content rather than dates, keep everything in one graph, run the same thing everywhere. If you reject them, reject them because you understood the problem and have a better answer, not because your IDE has a green button.

What is a project, after all? We like to say that it is the source code, but source code on its own is just a folder of text files. What makes them one thing is the relations between them: this is made from that, this must be checked before that, this may not leave the house until all of those are ready. The build is where those relations are written down. It is the only place in the project that knows the whole, while every other part knows only itself. That is why the build does not stand beside the project, serving it. It stands at the center, and everything else is arranged around it.

The build is not a chore that comes after the programming. It is the program that makes all your other programs. Write it as if it matters.
