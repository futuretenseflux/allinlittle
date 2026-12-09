# Voice, with a sample passage

The built content should read like a classic novel: continuous, alive, and fully understandable to someone meeting each idea for the first time. This file says what that means in practice and shows it once.

## What "like a novel" means here

A novel keeps a reader going because each scene raises a question that the next scene answers, and because nothing appears that the reader has not been prepared for. Those two properties are what the builder must reproduce. Ornament is not the point.

1. **One narrator, beside the reader.** "We", present tense. The narrator has done this before and is doing it again with the reader, at the reader's pace.
2. **Scenes, not sections.** A chapter is a run of scenes separated by a line of white space. Inside the narrative there are no headings, no bullet lists, no bold key terms, no boxes, no "key takeaways". The only apparatus is the unit's last page.
3. **Something concrete opens every scene.** A number, a picture, the output of a program the reader has just run.
4. **Show, then name.** The thing appears and is used before it gets its name. A term in the spec's `introduces` list is defined exactly once, in the sentence after the reader has seen what it names.
5. **Equations are sentences.** Each is led into by words, sits in the grammar of its sentence, and is read aloud in plain words the first time its form appears.
6. **Code is part of the story.** It arrives when the story needs it, in blocks of at most twenty lines, followed by what it actually printed. Numbers quoted in the narrative come from a real run recorded in the build log, never from the builder's expectation.
7. **Nothing points outside what the reader holds.** Every table, output and number is produced by code shown in the chapter or by a named cell of the unit's notebook. The narrative never mentions the build log, the spec, or a file the reader has not been given. A function is called only after its signature has been shown.
8. **Difficulty is admitted.** Where a step is hard, say what makes it hard and stay with it. Never "simply", "just", "obviously", "clearly", "it is easy to see".
9. **Recognition scenes are short and explicit.** When a Key returns, the narrator says so, names the unit where it was taught, repeats its fixed sentence, and shows the correspondence part by part. Then moves on.
10. **History only when it explains the shape of an idea.** A person or a date appears when knowing it makes the idea easier to hold; otherwise not.
11. **Plain words.** Short words where they exist. One idea per sentence when the idea is new. No exclamation marks, no jokes that stall the scene, no addressing the reader's feelings, no rhetorical questions except the one that opens the unit.
12. **Length.** Six to ten thousand words of narrative per unit, plus notebooks. Longer is a sign that the unit is teaching something not on its Must-teach list.

## Sample passage

From U03, *Downhill*, beat 3. The reader has the error curve of the one-knob machine from U02 on screen and has just been asked whether the downhill direction can be known without trying both ways. They know what the slope of a straight line is, from beat 2. They have never met a derivative.

> Put a point on the error curve at *w* = 2 and look at what surrounds it. From where we stand the curve is a bowl. Now move closer, until the screen shows only the stretch from 1.9 to 2.1. The bowl has almost gone; what is left looks like a ramp. Closer again, from 1.99 to 2.01, and the eye cannot tell it from a line drawn with a ruler.
>
> A straight line has a slope, and we know how to measure one: go a little way along, see how far you have risen, and divide the rise by the distance. So let us do that here. Call the little way *h*. With *h* = 1 the error climbs from 5 at *w* = 2 to 13 at *w* = 3, which is 8 up for 1 along. With *h* = 0.1 it climbs 0.62, and 0.62 divided by 0.1 is 6.2. Shorten the step again and we get 6.02. Again, 6.002.
>
> The answers are heading somewhere. Each time the step shrinks, the answer changes by less, and the number it is closing on is 6. We never set *h* to zero, and we have no need to: nothing divided by nothing would tell us nothing. What we have instead is a row of honest measurements, each made over a shorter stretch than the one before, agreeing more and more closely on a single number.
>
> That number is the steepness of the curve at the one point *w* = 2. It is positive, so at *w* = 2 the error rises as *w* rises, and the way down is to make *w* smaller. We found that out without trying *w* = 1.9 at all. The number has a name, the derivative of the error at *w* = 2, and from here to the end of this book, whenever a machine learns, this is the number it will be asking for.

What the passage does, for builders to imitate:

- It opens on something already on the reader's screen.
- It uses the one fact the reader has (slope of a line) to reach the new one, and says so.
- Every number is real: the curve is 2*w*² − 2*w* + 1, and the four quotients are what a program prints.
- The worry about dividing by zero is met at the moment a careful reader would have it.
- The term arrives in the last paragraph, after the thing.
- The last sentence tells the reader why this matters for everything ahead, in one clause, and stops.

## The same content, done wrong

> **Definition (Derivative).** The derivative of *f* at *w* is *f*′(*w*) = lim_{*h*→0} (*f*(*w* + *h*) − *f*(*w*)) / *h*. Intuitively, it's simply the slope of the tangent line. **Key takeaway:** the sign of the derivative tells us which way is downhill!

Every statement in it is true. It names before showing, leans on two terms the reader has not met (limit, tangent), says "simply" about the hardest idea in the unit, and hands the reader a conclusion they have not earned.

## Registers other than narrative

- **Exercises** are written as direct instructions in the second person. They may use numbered steps.
- **The last page** is apparatus: the unit's cards, its recognitions in one line each, and the exit check. Tables are allowed.
- **Frontier slots** in Book VII are written in the same narrative voice but in dated sentences ("As of December 2026, …") and are wrapped in slot markers so they can be replaced without touching the scene around them.
