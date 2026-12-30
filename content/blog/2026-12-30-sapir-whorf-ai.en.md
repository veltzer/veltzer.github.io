+++
date = 2026-12-30
description = "If every language were its own way of thinking, one machine could not learn a hundred of them so easily. Language models, opened up, show shared thoughts and many ways to say them."
slug = "sapir-whorf-ai"
title = "Knocking Out Sapir-Whorf with AI: One Model, a Hundred Languages, the Same Thoughts"

[taxonomies]
tags = ["science", "technology", "philosophy"]
+++

*One model, a hundred languages, the same thoughts.*

There is an idea about language that educated people love to repeat: each language is a different way of thinking. Learn a new language, they say, and you gain a new mind. Lose a language, and humanity loses a way of seeing the world.

The idea is known as the Sapir-Whorf hypothesis, after the linguists Edward Sapir and Benjamin Lee Whorf. I have never believed it. For most of its life it was hard to test, because you cannot take a mind apart and check which language it thinks in.

Then we built machines that speak.

## The experiment nobody planned

Nobody built large language models in order to test Sapir-Whorf. But look at what happened when we built them.

Teaching a machine to speak one language well was one of the hardest problems in computer science. It took decades. Teaching it to speak a hundred was not a hundred times harder. It was not a new problem at all. Engineers did not have to invent an English mind, a Chinese mind and a Hebrew mind. They used the same architecture and the same training method, and they added more text.

If every language carried its own way of thinking, this should not have worked so easily. A hundred languages would be a hundred kinds of thought, and a single model would have to become a hundred different thinkers. Instead we got one thinker with a hundred ways to express itself.

And it speaks them well. Where a model is weak, it is typically in languages that have little text to learn from. The dividing line is the amount of data, not how exotic the grammar is.

## Looking inside

We can do better than judge from the outside, because a model, unlike a brain, can be opened.

Researchers at Anthropic [asked their model for the opposite of "small"](https://www.anthropic.com/research/tracing-thoughts-language-model) in several languages and watched what happened inside. The same internal concepts of smallness and oppositeness lit up each time and led to the concept of largeness. Only then did it come out as a word in the language of the question.

Another team [trained models on different mixtures of languages](https://arxiv.org/abs/2511.10840) and found the same structure: in the middle of the network the languages share a common space, and the specific language appears mostly towards the end. This was true even when English was left out of the training, so it is not simply English in disguise.

The thought is shared. The language is how it gets out.

## The same map

My favorite piece of evidence is older and simpler.

A computer can build a map of the words of a language just by reading text. Words that are used in similar ways are placed close together: "cat" is near "dog", and both are far from "parliament". Build such a map for English. Build another one for a different language, separately, from different text.

In 2017 researchers showed that you can [lay one map on top of the other](https://arxiv.org/abs/1710.04087) and get a working dictionary, without giving the computer a single translated sentence. It worked even for languages as distant as English and Chinese.

Think about what this means. If the speakers of different languages carved up the world in deeply different ways, their maps would have different shapes, and no amount of turning would make them fit. But they do fit. Not perfectly, but well enough to translate. Different peoples, on different sides of the planet, with unrelated languages, have drawn roughly the same map, because they live in the same world and have the same kind of brain.

## "But the model averages the differences away"

This is the best reply that a defender of Sapir-Whorf can give. Maybe the differences are real, and the model simply blurs them into one bland average.

If that were true, we would see the damage. A model that had averaged away the Japanese way of thinking would speak Japanese like a tourist. It would be grammatical and wrong. But the models speak the major languages fluently, with their idioms, their manners and their jokes. If you can remove the supposed way of thinking and nothing goes missing, then perhaps it was never there.

## "But the model thinks in English"

There is a sharper objection. [One study](https://arxiv.org/abs/2502.15603) looked inside several models and concluded that the common space is not neutral. When these models write in French or Chinese, they often seem to choose the important words in something close to English first, and only then translate them. How strongly they do this varies from model to model, and the one that did it least was the one its makers had trained most deliberately on many languages.

Let us suppose that this is right. It does not rescue Sapir-Whorf. It makes things worse for it. If a machine can do its thinking close to English and still write good French and good Chinese, then French and Chinese did not require a different way of thinking. An accent on the inside is not a different mind. It only tells you which language the machine read the most.

## What is left

To be fair, Sapir-Whorf comes in two versions.

The strong version says that your language determines what you can think. Few researchers defend it today. Whorf's most famous example was that the Hopi have no concept of time like ours, and it collapsed when a linguist studied their language carefully and found it full of ways to talk about time.

The weak version says that language nudges thought a little, and there is some evidence for that. Russian has separate basic words for light blue and dark blue, and in [a well-known experiment](https://langcog.stanford.edu/papers/winawer2007.pdf) Russian speakers were slightly faster at telling two blues apart when the colors fell on different sides of that line. The gain was about a tenth of a second.

I am happy to grant the tenth of a second. But look at how far we have fallen. We were promised different worlds, and we got a slightly faster reaction to shades of blue. An English speaker sees the same two blues. He just needs two more words to describe them.

It is also true that a language model is not a human being, and that what happens inside it does not prove what happens inside us. But these models learned from what we wrote, billions of us, in all of our languages. If there were a hundred different ways of thinking in those texts, the machine that read them all should have found them. It found one.

## Why it matters

This is not only a debate for linguists. "Each language is a unique way of thinking" is one of the main arguments for why the world needs thousands of languages, and why we should not even ask [what they cost us](@/blog/2026-12-29-uncounted-cost-many-languages.md).

You may love your language. You may want to keep it for its songs, its history, or because your grandmother spoke it. Those are good reasons. But do not tell me that a thought will be lost to humanity without it. Whatever can be thought in one language can be thought in another. We have now built a machine that demonstrates it, a hundred languages at a time.
