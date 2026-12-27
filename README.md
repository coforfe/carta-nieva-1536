# The paper that should have been burned: the Count of Nieva's cipher, 1536

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1536).

> **Status: the key has been found and the paper can be read in full.** The key was drawn from one part of the paper and tested on another part set aside. A word or two remain doubtful. The work still needs review by an expert. [Here is the reading](lectura_carta_nieva_1536.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-paper-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What next](#what-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 26 December 2026.*

In 1536 the Count of Nieva was travelling through Italy with Charles V. From there he sent to Spain a sheet in cipher with dangerous news, and asked for it to be burned. It is kept at the Biblioteca Nacional de España (Mss/1757, f. 36). We looked for earlier readings and found none, without exhausting the search; archives and printed editions have not been checked.

This is a historical and linguistic study. “Cipher”, “key” and “decipher” refer only to these sixteenth-century texts.

![A sheet with sixteen lines of cipher and, at the end, a few words in ordinary Spanish](docs/img/papel_en_cifra.jpg)

*Folio 36r. The box marks the beginning: “There is much doubt that we shall go to Spain as soon as was being said”. Below, in clear: “I beg your lordship…”, and overleaf, “…to have this paper burned at once”. Photo: Biblioteca Nacional de España, Mss/1757, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** Intrigue at the emperor's court. The Duke of Alba has offered a hundred thousand ducats to the ministers Cobos and Granvelle so as to stay in Rome as vicar of the Empire. News has just come that the King of France is attacking Savoy: “we have war on our hands”.
- **The system is very simple:** one sign per letter, with the words kept apart.
- **The key works on text that was not used to make it.** In the five lines set aside every sign has a value, and Spanish comes out (test 1).

### What we do not know

- **The exact date.** The paper carries none. From what it says, it seems to be of February or March 1536, in Naples (inferred).
- **Whether “Ginba” is Geneva.** It is the most likely.
- **Whether the bribe is true.** Nieva reports it from hearsay.

**The paper and the letter beside it.** The inventory joins them and dates them in Arnedo, 16 January 1536. The paper was written in Italy, and the letter seems to be of January 1537 (inferred; [the reasons](lectura_carta_nieva_1536.en.md#when-and-where-it-was-written)).

It is a sister project of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530), the one from [Rome of 1573](https://github.com/coforfe/carta-roma-1573), the 1575 letters from [Paris](https://github.com/coforfe/carta-paris-1575) and the [Duke of Gandía](https://github.com/coforfe/carta-gandia-1575), the one from [Laxenburg of 1632](https://github.com/coforfe/carta-laxenburg-1632), the [Cardinal of Aragón's cipher](https://github.com/coforfe/cartas-aragon-1675) and the London letters of [1624](https://github.com/coforfe/carta-londres-1624) and [1687](https://github.com/coforfe/carta-londres-1687).

<!-- contexto -->
## Historical context and people

**Why it was written.** Charles V was returning victorious from Tunis and spending the winter in Italy. The Duke of Milan had just died childless, and France and Spain were again disputing his duchy.

**What was worrying them.** Two things. Abroad, war: a courier has just brought news that the King of France is attacking the Duke of Savoy, the Emperor's ally. At court, power: Nieva reports, from hearsay, that the Duke of Alba has offered the two chief ministers a hundred thousand ducats to stay in Rome as vicar of the Empire. Writing that down could cost him dearly.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fernando_%C3%81lvarez_de_Toledo,_III_Duque_de_Alba,_retratado_por_Antonio_Moro.jpg"><img src="docs/img/retratos/1536_duque_de_alba.jpg" width="110" alt="Portrait of The Duke of Alba"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Fernando_%C3%81lvarez_de_Toledo,_3rd_Duke_of_Alba">The Duke of Alba</a></b><br>offers the money, rumour has it</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Jan_Gossaert_(called_Mabuse)_(Netherlandish_-_Portrait_of_Francisco_de_los_Cobos_y_Molina_-_Google_Art_Project.jpg"><img src="docs/img/retratos/1536_francisco_de_los_cobos.jpg" width="110" alt="Portrait of Francisco de los Cobos"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francisco_de_los_Cobos">Francisco de los Cobos</a></b><br>the Emperor's minister</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Le_Titien_(attribu%C3%A9_%C3%A0)_%E2%80%93_Portrait_de_Nicolas_Perrenot_de_Granvelle_%E2%80%93_Mus%C3%A9e_du_Temps,_Besan%C3%A7on.jpeg"><img src="docs/img/retratos/1536_granvela.jpg" width="110" alt="Portrait of Granvelle"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Nicolas_Perrenot_de_Granvelle">Granvelle</a></b><br>the Emperor's minister</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Francesco_Maria_della_Rovere,_Duke_of_Urbino_(by_Titian)_%E2%80%93_Galleria_degli_Uffizi,_Florence.jpg"><img src="docs/img/retratos/1536_duque_de_urbino.jpg" width="110" alt="Portrait of The Duke of Urbino"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francesco_Maria_I_della_Rovere">The Duke of Urbino</a></b><br>candidate for captain general</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:CharlesIIIofSaboy-byJeanClouet.jpg"><img src="docs/img/retratos/1536_carlos_iii_de_saboya.jpg" width="110" alt="Portrait of Charles III of Savoy"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_III_of_Savoy">Charles III of Savoy</a></b><br>under attack</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_Ier_Louvre.jpg"><img src="docs/img/retratos/1536_francisco_i.jpg" width="110" alt="Portrait of Francis I of France"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francis_I_of_France">Francis I of France</a></b><br>the attacker</sub></td>
</tr>
</table>

- *Writer:* the **[Count of Nieva](https://es.wikipedia.org/wiki/Condado_de_Nieva)** (the title, in Spanish), travelling with the court (inferred from the handwriting).
- *Recipient:* “Your lordship”, probably the **[Constable of Castile](https://en.wikipedia.org/wiki/Pedro_Fern%C3%A1ndez_de_Velasco,_3rd_Duke_of_Fr%C3%ADas)**, to whom Nieva's other letters are addressed.
- *Mentioned:* the **[Duke of Alba](https://en.wikipedia.org/wiki/Fernando_%C3%81lvarez_de_Toledo,_3rd_Duke_of_Alba)**; **[Francisco de los Cobos](https://en.wikipedia.org/wiki/Francisco_de_los_Cobos)** and **[Nicolas Perrenot de Granvelle](https://en.wikipedia.org/wiki/Nicolas_Perrenot_de_Granvelle)**, the Emperor's ministers; the **[Duke of Urbino](https://en.wikipedia.org/wiki/Francesco_Maria_I_della_Rovere)**, a candidate for captain general; **[Pedro de la Cueva](https://es.wikipedia.org/wiki/Pedro_de_la_Cueva_y_Velasco)** (in Spanish), who is losing favour; the **[Duke of Savoy](https://en.wikipedia.org/wiki/Charles_III_of_Savoy)** and the **[King of France](https://en.wikipedia.org/wiki/Francis_I_of_France)**.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **The Duke of Alba:** Antonis Mor, 1557. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fernando_%C3%81lvarez_de_Toledo,_III_Duque_de_Alba,_retratado_por_Antonio_Moro.jpg)
- **Francisco de los Cobos:** Jan Gossaert, about 1530-1532. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Jan_Gossaert_%28called_Mabuse%29_%28Netherlandish_-_Portrait_of_Francisco_de_los_Cobos_y_Molina_-_Google_Art_Project.jpg)
- **Granvelle:** attributed to Titian, 1548. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Le_Titien_%28attribu%C3%A9_%C3%A0%29_%E2%80%93_Portrait_de_Nicolas_Perrenot_de_Granvelle_%E2%80%93_Mus%C3%A9e_du_Temps,_Besan%C3%A7on.jpeg)
- **The Duke of Urbino:** Titian, 1536-1538. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Francesco_Maria_della_Rovere,_Duke_of_Urbino_%28by_Titian%29_%E2%80%93_Galleria_degli_Uffizi,_Florence.jpg)
- **Charles III of Savoy:** attributed to Jean Clouet or Defendente Ferrari, early 16th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CharlesIIIofSaboy-byJeanClouet.jpg)
- **Francis I of France:** Jean Clouet, about 1527-1530. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_Ier_Louvre.jpg)

</details>

<!-- /contexto -->

## What the paper says, in Spanish and English

The spelling of the paper is kept, except for ñ, which is written there as double n; punctuation, capitals and accents are ours. “[ ]” is what is missing, or corrects a slip. Read by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| **En cifra** | **In cipher** |
| Muoha [Mucha] duda se pone en que iremos a España tan presto como se dezía, por algunas rrazones que aún no están tan claras que las podamos sauer. Témese la ida de Alemaña. Tan bien se dize que an ido a llam[a]r al duque de Urbino para dalle el cargo de capitán gen[e]ral. | There is much doubt that we shall go to Spain as soon as was being said, for some reasons not yet clear enough for us to know them. The journey to Germany is feared. It is also said that they have gone to call the Duke of Urbino, to give him the post of captain general. |
| El duque de Alua desea mucho quedar en Rroma dor [por] bicario del inperio, i procúralo con todas sus fuerças; i anme cert[i]ficado que a cfrecido [ofrecido] a Cobos i a Granbela de dalles cien mil ducados porque se lo den despachado. Cargo es que no ai ombre en el mundo que no le tomse [tomase], porque ai de estar debaxo de su mano el que fuere mquí [aquí] bisorrei i todos los enbaxadores que el enperador tubiere en Italia. | The Duke of Alba greatly wishes to stay in Rome as vicar of the Empire, and strives for it with all his strength; and I have been assured that he has offered to give Cobos and Granvelle a hundred thousand ducats to have it settled for him. It is a post no man in the world would refuse, because whoever is viceroy here, and all the ambassadors the emperor may have in Italy, are to be under his hand. |
| La ora de aora es benida posta que tr[a]e nueua como el rrei de Francia m [ha] tomado al duque de Saboia a Ginba [Ginebra?]. Si esto es berdad, la gerr[a] tenemos en las manos, pues el enperador no puede dexar de aiudar al duque. De todo será buestra señ[o]ría abisado. | This very hour a courier has come with news that the King of France has taken Geneva [?] from the Duke of Savoy. If this is true, we have war on our hands, for the emperor cannot fail to help the duke. Your lordship will be kept informed of everything. |
| Don Pedro de la Cueua no está tan adelante como solía; la causa él la deue sauer. | Don Pedro de la Cueva is not as well placed as he used to be; he must know the reason himself. |
| **Sin cifra** | **In clear** |
| Este papel suplico a v(uest)ra s(eñorí)a que mande luego quemar, porque ansý cunple a my y a todos. A Arnedo no escryvo nada desto, ny quyero que lo sepan, porque no me maten que me vaya. | I beg your lordship to have this paper burned at once, for so it suits me and everyone. To Arnedo I write nothing of this, nor do I want them to know, so that they do not pester me to death to leave. |

<!-- /texto -->

With the doubts, the date and who is who: [reading in English](lectura_carta_nieva_1536.en.md) · [in Spanish](lectura_carta_nieva_1536.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **simple substitution**: each letter is replaced by another letter or a number, always the same ones. There are no syllables and no words with a sign of their own, and the words are nearly always kept apart. It is one of the easiest ciphers of this series.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the paper itself. Most of it is the alphabet shifted in blocks: m to s are written a to g; d to g are written r to u; and a, b, c are q, p, o.

| Letter | Is written | Times |
|:---:|:---|:---:|
| **a** | q | 107 |
| **b** | p | 16 |
| **c, ç** | o | 23 |
| **d** | r | 57 |
| **e** | a tall s, like an 8 | 119 |
| **f** | t | 5 |
| **g** | u | 7 |
| **h** | m | 3 |
| **i, y** | a tall i | 38 |
| **l** | n | 40 |
| **m** | a | 22 |
| **n** | a 6 | 49 |
| **o** | c | 68 |
| **p** | a theta, ϑ | 18 |
| **q** | e, before u | 18 |
| **r** | f | 54 |
| **s** | g | 41 |
| **s** | e, elsewhere | 9 |
| **t** | y | 24 |
| **u, v** | a 2 | 49 |
| **x** | a crossed 6 | 3 |
| **z** | a c with two strokes to its right | 3 |

![Chart with a photo of each sign and, below in red, the letter it stands for](docs/img/cartilla.jpg)

*One example of each sign. Photos: Biblioteca Nacional de España, Mss/1757, f. 36r, CC BY 4.0; cropped and enlarged.*

**The “e” has two values.** Before “2” it is q (“que”, “duque”); elsewhere it is s, like the g.

![A line of cipher with its letter below each sign: mucha duda se pone en que iremos](docs/img/linea.jpg)

*The beginning of the paper: “There is much doubt that we shall go…”. Photo: Biblioteca Nacional de España, Mss/1757, CC BY 4.0; cropped, with the values added.*

**How certain it is.** The table was closed with eleven lines and read the other five without any change. The x and the z occur 3 and 3 times.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### Test 1 and first reading · 26 December 2026

![A line of cipher with each letter below](docs/img/linea.jpg)

*“There is much doubt that we shall go to S[pain]”. Photo: Biblioteca Nacional de España, Mss/1757, CC BY 4.0; cropped, with the values added.*

**In one sentence:** the key comes from the paper itself and reads the part set aside without any change.

- **The key was drawn from eleven lines** and closed before the other five were copied.
- **It works on them:** no sign of 208 without a value, and Spanish far better than that of 1,000 shuffled keys.
- **The draft on folio 40 is not the solution.** It is the draft of another cipher letter by Nieva. We looked at it after reading the paper.

**A prediction that failed.** We expected at least 60 % of the letters to fall in words of *Don Quixote* of four letters or more, and it was 55 %. Passages of *Don Quixote* itself give between 44 and 85 %, so we asked too much of so short a text. The criterion has not been changed after seeing it.

**What cannot be claimed.** That we are the first to read it. Whoever received the paper had the key.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the five lines set aside? | **Yes**, with one prediction of three failed. Without a value, 0 of 208 signs; naturalness, −1.01 (−1.30 was required; the best of 1,000 shuffled, −1.56; *Don Quixote*, −0.95 to −0.69); letters in known words, 55 % (60 % was expected; the best shuffled, 14 %) |

Naturalness measures how much the letter sequences resemble those of the Spanish of *Don Quixote*: the closer to 0, the more Spanish. It cannot be compared with that of the other projects.

## What next

1. Review of the reading by an expert in palaeography or in the period.
2. Look at “Ginba” on the original.
3. Look for another source on the Duke of Alba and the vicariate of the Empire in 1536.

## Limits

- A single transcription, with no second reader.
- **The check is not blind:** whoever copied the part set aside already knew the key, and had seen it before at thumbnail size.
- The date and place are inferred.
- The prediction was saved in the history before the result, but that history was made on the author's computer.

## Where to read the results

| File | Content |
|:---|:---|
| [`lectura_carta_nieva_1536.en.md`](lectura_carta_nieva_1536.en.md) | **Reading** in English, with doubts and notes |
| [`lectura_carta_nieva_1536.md`](lectura_carta_nieva_1536.md) | The same reading, in Spanish |
| [`informe_carta_nieva_1536.md`](informe_carta_nieva_1536.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_v1.txt`](resultados/edicion_v1.txt) | What the key gives, line by line |
| [`resultados/transcripcion_v1_trabajo.txt`](resultados/transcripcion_v1_trabajo.txt) | The signs of the eleven working lines |
| [`resultados/transcripcion_v1_reserva.txt`](resultados/transcripcion_v1_reserva.txt) | The signs of the five set aside |
| [`resultados/prediccion_1.md`](resultados/prediccion_1.md) | What was expected of test 1, written beforehand |
| [`analisis/tabla_1536.py`](analisis/tabla_1536.py) | The closed key |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

You need Python 3.11, and Pillow for the figures. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/tabla_1536.py resultados/transcripcion_v1_trabajo.txt
python3 -I analisis/prueba_reserva.py .
python3 -I analisis/generar_textos.py .
```

The first command compares hashes; the second reads the working lines; the third repeats test 1 (it needs *Don Quixote*); the fourth checks the reading against the key, letter by letter. The transcription was made by a model looking at the images, so no script can repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Colección documental del reinado del Emperador Carlos*, Mss/1757, images 39 to 41 ([record](https://bnedigital.bne.es/bd/es/card?id=87962e33-0e02-45ca-8c39-3eded2e35e73)), CC BY 4.0.
- The lead that the paper was undeciphered comes from Cyphersolver ([entry 11978](https://cyphersolver.com/solve/11978.html)).
- Comparison text for test 1: Cervantes, *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
