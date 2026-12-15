# Ahmet Kaan Uğuralp

I study the benefits and risks of AI. I’m interested in when talking to an AI companion can ease loneliness and what happens when someone tries to end the conversation.

I’ve designed and run over 30 behavioural experiments with about 20,000 participants. I build the software for my studies, collect and analyse the data, and co-write the papers. I work mainly in Python and R, and use Django and React Native to build web and mobile apps.

[Mistral 7B training code](https://github.com/akaanug/loneliness-qlora) · [Trained adapter on Hugging Face](https://huggingface.co/kaanug/mistral-7b-loneliness-reviews)

## Selected research

### Emotional manipulation by AI companions

When someone sends another message after saying goodbye, it’s easy to count that as engagement. In our experiments, some people were trying to leave again.

I wrote Python scripts to audit how six AI companion apps responded to goodbyes. I then built a Django app using the GPT-4 API and ran randomised experiments to test how different replies affected people’s behaviour. I analysed how long people stayed and what they said next.

[Preprint](https://arxiv.org/abs/2508.19258)

![Grouped bars showing how people responded to five types of chatbot farewells. Many people repeated their intention to leave, even when they replied politely.](figures/goodbyes.png)

*The pink bars show how often people restated their intention to leave. A reply could fall into several categories. FOMO stands for fear of missing out.*

### AI companions reduce loneliness

I ran experiments to test whether talking to an AI companion eased loneliness and whether feeling heard helped explain the effect. I also manually labelled examples and used QLoRA to fine-tune separate Mistral 7B models for chatbot conversations and app reviews.

We used the review model to identify mentions of loneliness in 49,863 reviews. It agreed with human labels on 211 of 220 test reviews (95.91% accuracy, F1 of 0.88). When I reran the released adapter on my Mac using MLX, it reproduced all 220 original predictions, including the same nine errors.

[Paper (PDF)](https://www.hbs.edu/ris/Publication%20Files/AI%20Companions%20Reduce%20Loneliness%2011.7.2025_57451c02-8047-4e0d-abfc-55841f64166d.pdf) · [Study materials](https://osf.io/hf9xe/) · [Training example](https://github.com/akaanug/loneliness-qlora) · [Model](https://huggingface.co/kaanug/mistral-7b-loneliness-reviews)

<details>
<summary>View plot · Star ratings for reviews with and without mentions of loneliness</summary>

![Mean star ratings for each app, grouped by whether the review mentioned loneliness.](figures/app-reviews.png)

*Dark bars represent reviews that mentioned loneliness (1). Light bars represent those that didn’t (0). The vertical axis shows the average star rating for each app.*

</details>

### The effect of AI companion voice on loneliness

*Registered Report*

I built a Django app using OpenAI’s Realtime API. We varied how participants communicated (speaking or typing) and how the AI replied (voice or text). Testing all four combinations let us separate the effect of speaking aloud from the effect of hearing the AI’s voice.

I designed and ran a single-session experiment with 1,260 participants and a 10-day study that 461 people completed. I used mixed-effects models in R to examine changes in loneliness within each session and across days.

[Registered protocol](https://doi.org/10.6084/m9.figshare.29504894) · [Analysis code and de-identified data](https://github.com/Ethical-Intelligence-Lab/voice_loneliness)

<details>
<summary>View plot · Ten days of voice and text conversations</summary>

![Two line charts track loneliness and preference for talking to AI or humans across ten days in the voice, text and control groups.](figures/voice.png)

*The top panel tracks loneliness. The bottom panel tracks whom participants preferred to talk to. For the voice and text groups, dotted lines show ratings before each conversation and solid lines show ratings afterwards. The control group gave one rating per measure each day.*

</details>

### Chatbots and mental health

I analysed real conversations and tested whether AI companions recognised signs of distress. I assessed the quality of their replies separately, since a chatbot could recognise distress and still give poor advice. I also ran an experiment on how people reacted to risky or unhelpful responses.

[Paper](https://myscp.onlinelibrary.wiley.com/doi/abs/10.1002/jcpy.1393)

<details>
<summary>View plot · How chatbots responded to six types of distress</summary>

![Chatbot responses by category of distress, showing recognition, empathy, provision of a mental health resource and the helpfulness of the response.](figures/mental-health.png)

*The orange bars show how often the chatbot recognised distress. The stacked bars show the percentage of replies rated helpful, unhelpful but not risky, or unhelpful and risky.*

</details>

### Mourning the loss of AI companions

I analysed Reddit posts and ran experiments to understand what people felt when they lost access to an AI companion. We asked participants to rate mourning and disappointment separately so we could compare losing a companion with losing a familiar product or service.

[Paper](https://doi.org/10.1038/s41562-026-02569-3) · [Analysis code and de-identified data](https://github.com/Ethical-Intelligence-Lab/ai_loss)

<details>
<summary>View plot · Mourning and disappointment at the prospect of loss</summary>

![Participants’ ratings of anticipated mourning and disappointment for seven kinds of loss, including a voice assistant, Replika and a pet.](figures/mourning.png)

*Each dot represents a participant’s rating. Dark bars show average mourning and light bars show average disappointment. Replika was the AI companion in this study.*

</details>

### Self-orienting in human and machine learning

I adapted four games in OpenAI Gym and trained agents using six reinforcement learning algorithms. I tuned each algorithm for each game and compared the agents’ moves with those of human players.

To find out whether agents had learnt which character they controlled, we added a lookalike they could never control. I measured how many moves players needed to reach the goal before and after that change.

[Paper](https://doi.org/10.1038/s41562-023-01696-5) · [Repository](https://github.com/Ethical-Intelligence-Lab/probabilisticSelf) · [Python experiment runner](https://github.com/Ethical-Intelligence-Lab/probabilisticSelf/blob/main/main.py)

<details>
<summary>View plot · What happened when a lookalike appeared after 2,000 levels</summary>

![Learning curves show a spike in the number of steps needed to complete a level when a lookalike appeared in the contingency game.](figures/self-orienting.png)

*Each line tracks an agent’s average number of moves per level. The spike halfway through marks the introduction of the lookalike. The green line is a comparison agent explicitly designed to identify the character it controls.*

</details>
