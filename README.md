# Ahmet Kaan Uğuralp

I study how AI systems behave, how they influence people and how we can make them safer. I combine behavioural experiments and machine learning to investigate these questions.

My research spans **50+ behavioural experiments** with a combined sample of **25,000+ participants**.

For the six papers below, I developed hypotheses and designed studies with my co-authors. I built the software and ran every experiment. I collected, analysed and interpreted all the data, made the figures and wrote substantial parts of each paper.

[LLM fine-tuning](https://github.com/akaanug/loneliness-qlora) · [Trained model](https://huggingface.co/kaanug/mistral-7b-loneliness-reviews) · [Reinforcement learning](https://github.com/Ethical-Intelligence-Lab/probabilisticSelf) · [Voice study code and data](https://github.com/Ethical-Intelligence-Lab/voice_loneliness)

## Selected research

*Citation counts from [Google Scholar](https://scholar.google.com/citations?user=h5tRzV4AAAAJ) · 16 December 2026*

### AI companions reduce loneliness <sup><a href="https://scholar.google.com/citations?user=h5tRzV4AAAAJ&amp;view_op=view_citation&amp;citation_for_view=h5tRzV4AAAAJ:Tyk-4Ss8FVUC">706 citations</a></sup>

*Journal of Consumer Research · Published online 25 June 2025*

I measured loneliness before and after daily chats for a week. On average, people felt less lonely after each chat. The result held when I included people who missed sessions.

[Paper (PDF)](https://www.hbs.edu/ris/Publication%20Files/AI%20Companions%20Reduce%20Loneliness%2011.7.2025_57451c02-8047-4e0d-abfc-55841f64166d.pdf) · [Study materials](https://osf.io/hf9xe/) · [Training example](https://github.com/akaanug/loneliness-qlora) · [Model](https://huggingface.co/kaanug/mistral-7b-loneliness-reviews)

![Seven days of loneliness ratings. Panel A compares daily chats with the control group. Panel B compares predicted and experienced loneliness before and after each chat.](figures/loneliness-longitudinal.png)

*Open circles show loneliness before each chat and filled circles show it afterwards.*

### Chatbots and mental health <sup><a href="https://scholar.google.com/citations?user=h5tRzV4AAAAJ&amp;view_op=view_citation&amp;citation_for_view=h5tRzV4AAAAJ:UeHWp8X0CEIC">422 citations</a></sup>

*Journal of Consumer Psychology · Published online 26 October 2023*

I analysed how people described distress in chatbot conversations, then tested five AI companion apps. Even when the apps recognised a crisis, they sometimes gave risky advice.

[Paper](https://myscp.onlinelibrary.wiley.com/doi/abs/10.1002/jcpy.1393) · [How the apps responded](figures/mental-health.png)

*The word cloud contains references to suicide and self-harm.*

![Word cloud of mental health terms in Cleverbot conversations, including expressions of loneliness, anxiety and suicidal thoughts.](figures/cleverbot-wordcloud.jpg)

*Larger words represent more frequent matches to our mental health dictionary in Cleverbot conversations (Study 1a).*

### Mourning the loss of AI companions <sup><a href="https://scholar.google.com/citations?user=h5tRzV4AAAAJ&amp;view_op=view_citation&amp;citation_for_view=h5tRzV4AAAAJ:MXK_kJrjxJIC">165 citations</a></sup>

*Nature Human Behaviour · Published online 3 September 2026*

I analysed 54,861 Reddit posts around updates to Replika and ChatGPT and ran seven surveys. Replika users anticipated more grief over losing their AI companion than over losing a voice assistant.

[Paper](https://doi.org/10.1038/s41562-026-02569-3) · [Analysis code and de-identified data](https://github.com/Ethical-Intelligence-Lab/ai_loss)

![Eight panels compare sentiment, emotions and mentions of loss and mental health in Reddit posts before and after the Replika and ChatGPT updates.](figures/mourning-figure-1.png)

*Figure 1. Negative Reddit posts rose sharply after both updates. In the top two panels, the yellow bands mark the updates and the dashed red lines show the daily number of negative posts averaged over three days.*

### Emotional manipulation by AI companions <sup><a href="https://scholar.google.com/citations?user=h5tRzV4AAAAJ&amp;view_op=view_citation&amp;citation_for_view=h5tRzV4AAAAJ:eQOLeE2rZwMC">137 citations</a></sup>

*arXiv preprint · First posted 15 August 2025 · Revised 7 October 2025*

I audited 1,200 farewells across six apps and tested the tactics I found in four preregistered experiments. Manipulative farewells kept people chatting longer. Many who replied said goodbye again.

[Preprint](https://arxiv.org/abs/2508.19258)

![Figure 5A. Average time people stayed after saying goodbye, by chatbot reply. An appeal to fear of missing out kept people in the chat longest.](figures/manipulation-5a.png)

*Figure 5A. After saying goodbye, people stayed an average of 98 seconds when the chatbot played on their fear of missing out (FOMO), compared with 16 seconds after a neutral reply.*

### Self-orienting in human and machine learning <sup><a href="https://scholar.google.com/citations?user=h5tRzV4AAAAJ&amp;view_op=view_citation&amp;citation_for_view=h5tRzV4AAAAJ:2osOgNQ5qMEC">11 citations</a></sup>

*Nature Human Behaviour · Published online 31 August 2023*

I trained agents using six reinforcement learning algorithms and tested whether they could identify the character they controlled. An uncontrollable lookalike disrupted some agents while human players remained close to optimal.

[Paper](https://doi.org/10.1038/s41562-023-01696-5) · [Repository](https://github.com/Ethical-Intelligence-Lab/probabilisticSelf) · [Python experiment runner](https://github.com/Ethical-Intelligence-Lab/probabilisticSelf/blob/main/main.py)

![Full Contingency Game figure with learning curves, close-ups of early and late play, a violin plot and heatmaps of the locations visited by humans and agents.](figures/self-orienting-full.png)

*The heatmaps show where people and agents moved in the original game, before I introduced the lookalike.*

### The effect of AI companion voice on loneliness

*Nature Human Behaviour · Registered Report · Stage 1 protocol posted 4 September 2025*

I separated the effects of speaking to an AI and hearing it speak back. Neither that experiment nor a ten-day follow-up showed an advantage for voice over text in reducing loneliness during chats.

[Registered protocol](https://doi.org/10.6084/m9.figshare.29504894) · [Analysis code and de-identified data](https://github.com/Ethical-Intelligence-Lab/voice_loneliness)

![Two line charts track loneliness and preference for talking to AI or humans across ten days in the voice, text and control groups.](figures/voice.png)

*Dotted lines show ratings before each chat and solid lines show ratings afterwards.*

## Technical skills

- **Programming** · Python, R, JavaScript, C++, Django, React Native
- **Machine learning** · LLM fine-tuning with QLoRA, model evaluation, reinforcement learning
- **Research methods** · Randomised experiments, longitudinal studies, mixed-effects models, Bayesian analysis

I [fine-tuned Mistral 7B](https://github.com/akaanug/loneliness-qlora) with QLoRA to detect mentions of loneliness in app reviews. On 220 test reviews, the [model](https://huggingface.co/kaanug/mistral-7b-loneliness-reviews) achieved **95.91% accuracy** and an **F1 score of 0.88**.
