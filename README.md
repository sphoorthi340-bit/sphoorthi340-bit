<a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/field-radio-poster-v1.webp"><img src="assets/field-radio-route-v1.gif" width="100%" alt="Explore Shashank Sphoorthi’s portfolio. Concept illustration of a handheld field radio with an alternate route across a contour map."></picture></a>

<h1><a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/">Explore my engineering portfolio ↗</a></h1>

<p><strong>Eight demos, with architecture diagrams, design decisions and source code.</strong><br><a href="assets/field-radio-poster-v1.webp">Static cover</a> · Cover: artist’s concept illustration, not my hardware.</p>

<p>I’m Shashank, an ECE undergraduate at Vasavi College of Engineering, Hyderabad, building embedded systems and testing what happens when a radio link drops. I’m also exploring how much an AI model can do on the device itself, offline.</p>

<details>
<summary><strong>Can the SOS still get through?</strong></summary>
<p>In my SAHAYAK simulation, a message follows <code>5 → 2 → 1</code>. Halfway through, relay <strong>2</strong> goes offline. Would you retry the same route or calculate a new one?</p>


<p>Retrying through 2 keeps hitting the failed link. When I exclude relay 2 and run the scoring function again, it picks <code>5 → 4 → 1</code>. The new report reaches the base.</p>
<p><a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/demos/mesh/">Replay the failure and recovery</a> · <a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/projects/mesh/">Inspect the design</a></p>
<p>This five-node scenario runs in software. My college demonstration used four physical nodes. The radio in the cover is concept art.</p>
</details>

<h2>Three things you can try</h2>

<p><strong>SENSE</strong> · <a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/demos/signal/">Follow a temperature reading from the LM35 to the ESP32 ADC.</a></p>
<p><strong>COMMUNICATE</strong> · <a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/demos/message/">See how a receiver checks an authenticated message.</a></p>
<p><strong>DECIDE</strong> · <a href="https://odisha-rice-predictor-i3mgr7kaaayr3nnzuspzks.streamlit.app/">Change the rainfall and compare rice yield estimates.</a> The hosted model may need a moment to wake up.</p>

<hr>
<p><a href="https://sphoorthi340-bit.github.io/Tech-Portfolio-Website/"><strong>All eight demos ↗</strong></a> · <a href="https://www.linkedin.com/in/shashank-sphoorthi-0b9445219/">LinkedIn</a> · <a href="mailto:sphoorthi340@gmail.com">Email</a></p>
