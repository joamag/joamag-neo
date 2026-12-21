{% extends "partials/layout.html.tpl" %}
{% block content %}
    {{ menu("blog") }}
    <section class="title">
        <h1>The return of the maker</h1>
        <h4>21-12-2026</h4>
    </section>
    <section class="blog">
        <p>
            AI is quietly merging three jobs back into one. The product manager, the product designer and the software engineer are collapsing into a single role: the maker.
        </p>
        <p>
            I think this is the biggest shift in how software gets built since I co-founded Hive in 2008. And in a strange way, it takes us back to where the industry started.
        </p>
        <h2>How we got here</h2>
        <p>
            For most of the last two decades, writing code was the expensive part. So we protected it. Someone decided what to build, someone else designed it, and engineers built it.
        </p>
        <p>
            That split made sense. It gave us roadmaps, specs, design systems and sprint rituals. It also gave us the large software organisations of the 2010s: hundreds of engineers, layers of product and design, and a lot of coordination in between.
        </p>
        <p>
            I think we’ll look back on the 2010s, and a bit of the 2020s, as the era of the big software org. It worked, but it was built around one constraint: building was slow and costly.
        </p>
        <h2>What AI changes</h2>
        <p>
            That constraint is going away. Turning a clear idea into working code gets cheaper every month. A prototype that used to take a sprint now takes an afternoon.
        </p>
        <p>
            When building gets cheap, the bottleneck moves. It’s no longer how fast you can write code. It’s knowing what to build, why, and how it should feel to use. Judgement and taste become the scarce skills.
        </p>
        <p>
            Handoffs become the slowest part of the loop. Writing a spec, waiting for designs and waiting for review now takes longer than building the thing and looking at it. Every handoff also loses context: the person who understands the problem is rarely the one who ships the fix.
        </p>
        <h2>The maker as the basic unit</h2>
        <p>
            So the unit of work shrinks. Instead of a PM, a designer and three engineers passing work between them, you get one person who owns the whole loop: talking to users, deciding what matters, shaping the interface, writing the code and shipping it.
        </p>
        <p>
            That person isn’t a 10x coder. They’re a generalist with taste, who can think like a product manager, sketch like a designer and use AI as their team.
        </p>
        <p>
            The specialist roles won’t vanish overnight. But they stop being separate stations on an assembly line and become skills inside one head, or inside a very small team.
        </p>
        <h2>Back to the origins</h2>
        <p>
            None of this is new. It’s how software started.
        </p>
        <p>
            In the late 70s and the 80s, whole products came from one person or a handful of people. VisiCalc, the first spreadsheet for personal computers, was built by Dan Bricklin and Bob Frankston. Matthew Smith made Manic Miner on his own. Elite came from two students, David Braben and Ian Bell. Jordan Mechner built Prince of Persia almost single-handedly.
        </p>
        <p>
            They had no product managers or design teams. They had an idea, a machine and the skills to take it all the way. The difference now is leverage: a maker today can build what once needed a whole company.
        </p>
        <h2>What this means</h2>
        <p>
            For engineers, the safest place to be is close to the problem. Learn to talk to users, write a one-page brief and care about how things look and feel. Code is becoming the easy part.
        </p>
        <p>
            For PMs and designers, the same applies in reverse. Those who can build will become makers. Those who only hand off will find fewer people to hand off to.
        </p>
        <p>
            For companies, it means smaller teams, more ownership and fewer layers. Hire people who can own a problem from start to finish, then give them the room to do it.
        </p>
        <h2>The maker is back</h2>
        <p>
            The software team isn’t dying. It’s shrinking back to its natural size: one person, or a few, with a clear idea and the tools to build it end to end.
        </p>
        <p>
            We spent forty years splitting the work apart. AI is putting it back together.
        </p>
    </section>
{% endblock %}
