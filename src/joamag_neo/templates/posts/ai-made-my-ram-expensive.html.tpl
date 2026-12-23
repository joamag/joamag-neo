{% extends "partials/post.html.tpl" %}
{% block post %}
        <p>
            The same gaming PC costs 56% more than it did a year and a half ago. It runs the same games, at the same speed.
        </p>
        <p>
            AI is the main reason. Data centers want every memory chip they can get, and the rest of us bid for what’s left. But the same AI is letting us squeeze the juice out of every transistor we already own.
        </p>
        <p>
            It takes, but it also gives. I wanted to see how much of each.
        </p>
        <h2 id="the-bill-of-materials">The bill of materials</h2>
        <p>
            I put together one mid-range gaming PC from the parts in the Tom’s Hardware build guide, once at its <a class="simple" href="https://web.archive.org/web/20251007095538/https://www.tomshardware.com/best-picks/best-pc-builds-gaming" target="_blank" rel="noopener">June 2025</a> prices and once at its <a class="simple" href="https://www.tomshardware.com/best-picks/best-pc-builds-gaming" target="_blank" rel="noopener">November 2026</a> ones.
        </p>
        <table>
        <thead>
        <tr>
        <th>Part</th>
        <th>Jun 2025</th>
        <th>Nov 2026</th>
        <th>Growth</th>
        </tr>
        </thead>
        <tbody>
        <tr>
        <td>Graphics card, RTX 5060 Ti 16GB</td>
        <td>$479</td>
        <td>$799</td>
        <td>+67% (1.7x)</td>
        </tr>
        <tr>
        <td>Memory, 32GB DDR5-6000</td>
        <td>$94</td>
        <td>$475</td>
        <td>+405% (5.1x)</td>
        </tr>
        <tr>
        <td>SSD, 2TB PCIe 4.0</td>
        <td>$159</td>
        <td>$360</td>
        <td>+126% (2.3x)</td>
        </tr>
        <tr>
        <td>Processor, Ryzen 7 7800X3D</td>
        <td>$384</td>
        <td>$348</td>
        <td>−9% (0.9x)</td>
        </tr>
        <tr>
        <td>Motherboard, AM5 with Wi-Fi</td>
        <td>$139</td>
        <td>$139</td>
        <td>0% (1.0x)</td>
        </tr>
        <tr>
        <td>Power supply, 750W</td>
        <td>$99</td>
        <td>$70</td>
        <td>−29% (0.7x)</td>
        </tr>
        <tr>
        <td>Cooler, 360mm liquid</td>
        <td>$74</td>
        <td>$80</td>
        <td>+8% (1.1x)</td>
        </tr>
        <tr>
        <td>Case</td>
        <td>$71</td>
        <td>$69</td>
        <td>−3% (1.0x)</td>
        </tr>
        <tr>
        <td><strong>Total</strong></td>
        <td><strong>$1,499</strong></td>
        <td><strong>$2,340</strong></td>
        <td><strong>+56% (1.6x)</strong></td>
        </tr>
        </tbody>
        </table>
        <p>
            The graphics card and the processor are the same models in both. For the rest, where the guide changed brands, I took the closest match.
        </p>
        <div class="image-container">
            <picture><source media="(max-width: 640px)" srcset="{{ url_for('static', filename = 'images/posts/ai-made-my-ram-expensive/charts/price-changes.phone.svg') }}" /><img src="{{ url_for('static', filename = 'images/posts/ai-made-my-ram-expensive/charts/price-changes.svg') }}" alt="Price change of each part between June 2025 and November 2026: memory up 381 dollars (5.1x), graphics card up 320 (1.7x), SSD up 201 (2.3x), cooler up 6, motherboard unchanged, case down 2, power supply down 29 and processor down 36, with the total up 841 (1.6x)" /></picture>
        </div>
        <p>
            Three parts explain the whole increase, and all three have memory chips inside: the RAM, the SSD and the graphics card, which carries 16GB of its own. Together they cost $902 more. Everything else, added up, got $61 cheaper.
        </p>
        <p>
            The RAM alone costs five times what it did. It used to be a quarter of the price of the processor, and now it’s more expensive than the processor. The guide even leaves it out of its totals, marked as “volatile”. When a shopping list gives up on a price, you know it’s bad.
        </p>
        <p>
            It may not be over. TrendForce <a class="simple" href="https://www.trendforce.com/presscenter/news/20260930-13258.html" target="_blank" rel="noopener">expected</a> memory contract prices to rise another 10% to 15% in the last quarter of 2026, and warned that the supply for PCs could shrink in 2027, as more of it moves to servers.
        </p>
        <h2 id="the-data-centers-feel-it-too">The data centers feel it too</h2>
        <p>
            It isn’t only the PC under the desk. Most of my servers live at Hetzner, a German host known for being cheap, and prices there exploded. After <a class="simple" href="https://www.hetzner.com/pressroom/statement-price-adjustment/" target="_blank" rel="noopener">a first increase in April</a>, new cloud servers in Europe went up <a class="simple" href="https://web.archive.org/web/20261022142746/https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/" target="_blank" rel="noopener">between 30% and 175% in June</a>. The smallest one with dedicated cores went from €15.99 to €42.99 a month, 169% more (2.7x).
        </p>
        <p>
            The servers you were already renting kept their price in June, as long as you didn’t resize them. So the best deal at Hetzner is now the server you already have.
        </p>
        <p>
            I have an old one there, and AI is constantly squeezing more out of it. On a schedule, it goes through the services that are running, looks at the RAM and the CPU each one uses, and optimizes what it finds. The same old hardware now runs way more services than before, and runs them way better.
        </p>
        <p>
            Hetzner didn’t cause the shortage. You’d think the companies that did would be immune to it. They aren’t, and what they do about it falls into three approaches.
        </p>
        <p>
            <strong>Reuse what you have.</strong> Meta is <a class="simple" href="https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400" target="_blank" rel="noopener">pulling old DDR4 memory out of retired servers</a> and fitting it into new ones that only support DDR5. It designed its own chip to make that work. It’s what every teenager with a screwdriver has done to an old PC, with a much bigger budget.
        </p>
        <p>
            <strong>Waste less.</strong> Google pointed an AI agent, <a class="simple" href="https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/" target="_blank" rel="noopener">AlphaEvolve</a>, at the way work is spread across its data centers. What it came up with recovers 0.7% of Google’s computing power, all the time. That sounds small until you remember whose data centers they are.
        </p>
        <p>
            <strong>Need less.</strong> Google also published <a class="simple" href="https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/" target="_blank" rel="noopener">TurboQuant</a>, which shrinks the working memory of an AI model by at least six times in its own tests, without making the answers worse.
        </p>
        <p>
            None of these needs a new factory. They all get more out of chips that already exist, and the same three approaches work at home.
        </p>
        <h2 id="the-computer-that-tunes-itself">The computer that tunes itself</h2>
        <p>
            My PC runs <a class="simple" href="https://omarchy.org" target="_blank" rel="noopener">Omarchy</a>, a Linux distribution that comes with opinions. One of them is that you shouldn’t have to tune it.
        </p>
        <p>
            It looks at how much memory the machine has and <a class="simple" href="https://github.com/omacom/omarchy/blob/quattro/default/systemd/zram-generator.conf.d/90-omarchy.conf" target="_blank" rel="noopener">sets part of it aside</a> to keep, compressed, what isn’t being used right now. If the memory still runs out, it <a class="simple" href="https://github.com/omacom/omarchy/blob/quattro/default/systemd/user/app.slice.d/10-oomd.conf" target="_blank" rel="noopener">closes the app that’s eating it</a> instead of letting the whole desktop go down.
        </p>
        <p>
            The interesting part is what comes next. Omarchy ships with <a class="simple" href="https://github.com/omacom/omarchy/blob/quattro/default/agents/skills/omarchy/SKILL.md" target="_blank" rel="noopener">instructions written for AI agents</a>, so I can ask for a change in plain words and the agent knows where everything lives. When an app crashes, the notification offers to put an agent on the case.
        </p>
        <p>
            It isn’t magic, and it won’t turn 16GB into 32GB. But an operating system that sets itself up, and then explains itself to the AI that will tune it further, is not the one I grew up with.
        </p>
        <h2 id="the-39gb-icon">The 39GB icon</h2>
        <p>
            I’m not one to throw stones, though. I vibe coded a file manager for Omarchy, and it had a bug: the little icon that follows the mouse when you drag a file could double in size every time I went from one type of file to another.
        </p>
        <p>
            One day it asked for <a class="simple" href="https://github.com/joamag/omarchy-plugins/pull/27" target="_blank" rel="noopener">39GB of memory</a>. For an icon. At November prices, that’s $580 of RAM.
        </p>
        <p>
            The system said no and took my whole desktop down with it. Omarchy can protect the desktop from a hungry app, but my file manager lives inside the desktop. It couldn’t protect me from myself.
        </p>
        <p>
            So AI makes it very easy to waste memory. It also makes it very cheap to go looking for the waste. That same week I went through my 14 Omarchy widgets, and before any of them is opened they went <a class="simple" href="https://github.com/joamag/omarchy-plugins/pull/32" target="_blank" rel="noopener">from 96MB to 19MB</a>.
        </p>
        <p>
            Nobody used to spend a day saving 77MB on a few widgets, because the day cost more than the memory. Now the day is cheap and the memory isn’t.
        </p>
        <h2 id="meanwhile-on-the-nes">Meanwhile, on the NES</h2>
        <p>
            If you want to see how little a computer really needs, look at the machines that never had much. The NES had an 8-bit processor running at 1.79MHz and 2KB of RAM. AI is giving old consoles and old hardware like it a second life, and bringing a lot of joy to the makers and tinkerers who never let go of them.
        </p>
        <p>
            A friend of mine, Tiago Silva, <a class="simple" href="https://x.com/tiagosilva/status/2133255571201466494" target="_blank" rel="noopener">asked an AI model</a> for a 64KB demo for a modern Mac, and then had it <a class="simple" href="https://demolab.tsilva.eu/syzygy/nes" target="_blank" rel="noopener">ported to eight older machines</a>, the NES among them. One prompt for each.
        </p>
        <div class="image-container">
            <img src="{{ url_for('static', filename = 'images/posts/ai-made-my-ram-expensive/syzygy-mac-nes.jpg') }}" alt="The title screen of the same demo on two machines: a detailed solar eclipse over glowing mountains on the Mac, and the same eclipse drawn with a few flat colors and large pixels on the NES" />
            <p class="caption">Syzygy on a Mac, on the left, and on an emulated NES, on the right. By <a class="simple" href="https://demolab.tsilva.eu/syzygy/nes" target="_blank" rel="noopener">Tiago Silva</a>.</p>
        </div>
        <p>
            Then there’s <a class="simple" href="https://www.bxfoundry.com/bx3d/" target="_blank" rel="noopener">BX3D</a>, an early prototype of a 3D engine for the NES. Benj Edwards designed it, and an AI model wrote all the code of the demo: a small island in the style of Super Mario 64, where you can run around and turn the camera. It runs on the original console, with nothing but a cartridge chip from 1990 to help.
        </p>
        <div class="image-container">
            <img src="{{ url_for('static', filename = 'images/posts/ai-made-my-ram-expensive/bx3d-river-fork.jpg') }}" alt="An old JVC television showing a gnome with a red cap running over a green island surrounded by blue water, seen in 3D" />
            <p class="caption">Oblo at River Fork, the demo of BX3D, on a real NES. Photo by <a class="simple" href="https://www.bxfoundry.com/bx3d/" target="_blank" rel="noopener">Benj Edwards, BX Foundry</a>.</p>
        </div>
        <p>
            The trick is to do the hard work in advance. The island is drawn beforehand from 32 angles, and all of them share the same tiny tiles. Reuse what you have and need less, in a console from the 80s.
        </p>
        <h2 id="so-who-wins">So, who wins?</h2>
        <p>
            For decades, the cheapest fix for slow software was next year’s computer. Memory kept getting cheaper, so wasting it made sense.
        </p>
        <p>
            That deal is off, at least for now. The hardware got expensive and the work of optimizing got cheap, both because of AI, and I think that changes what’s worth doing. It makes sense to juice every transistor again, the way people did when a processor only had a few thousand of them.
        </p>
        <p>
            So before paying $475 for 32GB, spend an afternoon asking an AI what is using the memory you already have.
        </p>
        <p>
            Do the gains make up for the price? Not yet, and not for everyone. The 0.7% goes to Google, while the $841 goes on the bill of whoever is building a PC this winter.
        </p>
        <p>
            AI made my RAM expensive, but my hardware better. I’d still like the old prices back.
        </p>
{% endblock %}
