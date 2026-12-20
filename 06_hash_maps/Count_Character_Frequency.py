# Count character frequency

def freq(text):
    frequency = {}

    for t in text:
        if t in frequency:
            frequency[t] += 1

        else:
            frequency[t] = 1
            

    return frequency

print(freq("programming"))


def freqcount(text):
    frequency = {}


    for t in text:
            frequency[t] = frequency.get(t, 0) + 1

    for t in text:
            if frequency[t] == 1:
                return frequency


    return None

print(freqcount("text"))


def count_adjacent(text):
     count = 0

     for i in range(len(text) - 1):
          if text[i] == text[i+1]:
               count += 1
     return count

print(count_adjacent("prrogram"))

def counter(text):
     count = 0
     repeats = []

     for ch in text:
          if ch not in repeats:
               repeats.append(ch)
               count += 1

     return count

print(counter("addd"))
          

