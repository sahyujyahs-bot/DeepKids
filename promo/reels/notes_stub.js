// A stand-in for the AI, used only to record the demo (the app calls SAMPLE.json): example notes with two deliberate mistakes.
exports.install = () => {
  const NOTES = "Photosynthesis\nPlants make their own food. They use sunlight, water and oxygen from the air.\n\nLeaves are green because of chlorophyll. Chlorophyll is the red substance in leaves that catches sunlight.\n\nThe leaf makes sugar as food, and gives out oxygen. The roots take in water from the soil.";
  const lesson = (t, g) => ({ title: t, summary: g, goals: ["By the end your child can explain " + g.toLowerCase()], words: [["chlorophyll", "the green substance in leaves that catches sunlight"], ["photosynthesis", "how plants make food from light, water and air"]],
    days: [{ n: 1, title: t, goal: g, steps: [{ kind: "read", title: "Read the notes", mins: 10, do: "Read the notes aloud together." }, { kind: "talk", title: "Talk it through", mins: 10, do: "Ask what the plant needs." }] }],
    worksheets: [{ title: t, sections: [["A. Check", [{ t: "mcq", p: "What do leaves use to catch sunlight?", opts: ["Chlorophyll", "Sand", "Soil"], a: 0 }]]] }],
    check: [{ q: "What gas do plants take in to make food?", a: "Carbon dioxide." }, { q: "Why are leaves green?", a: "Because of chlorophyll." }] });
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  SAMPLE = {
    limits: async () => ({ images: true, docs: true }),
    json: async (prompt) => {
      if (prompt.startsWith("Read the attached")) { await wait(1500); return { title: "Photosynthesis notes", topics: ["photosynthesis", "leaves", "chlorophyll", "sunlight", "plants make food"], text: NOTES }; }
      if (prompt.startsWith("Summarise")) { await wait(600); return { summary: "Plants make their own food using sunlight, water and carbon dioxide. Leaves are green because of chlorophyll, which catches the sunlight. The leaf makes sugar as food and gives out oxygen. The roots take in water from the soil.", points: ["Plants make their own food", "Chlorophyll is green and catches sunlight", "Roots take in water", "Leaves give out oxygen"] }; }
      if (prompt.startsWith("Write 8 questions")) { await wait(600); return { quiz: [["What do plants make?", "Their own food."], ["What makes leaves green?", "Chlorophyll."], ["What do roots take in?", "Water."], ["Which gas do leaves give out?", "Oxygen."], ["What gas do plants take in?", "Carbon dioxide."], ["What does a leaf make?", "Sugar."], ["What does a plant need from the sun?", "Light."], ["Where does the water come from?", "The soil."]].map(([q, a]) => ({ q, a })) }; }
      if (prompt.startsWith("Check this material")) { await wait(600); return { fix: [
        { said: "They use sunlight, water and oxygen from the air.", right: "They use sunlight, water and carbon dioxide from the air.", why: "Plants take in carbon dioxide, not oxygen. They give out oxygen." },
        { said: "Chlorophyll is the red substance in leaves.", right: "Chlorophyll is the green substance in leaves.", why: "Chlorophyll is green, which is why leaves look green." }] }; }
      if (prompt.startsWith("The material below")) { await wait(600);
        const K = allUnits().filter((u) => /leaf|leaves|plant|photosyn/i.test(u.title)).slice(0, 2).map((u) => u.k);
        return { lessons: [{ title: "How plants make food", pages: "part 1", summary: "Plants make food from light.", with: K }, { title: "Why leaves are green", pages: "part 2", summary: "Chlorophyll.", with: K.slice(0, 1) }] }; }
      await wait(600);
      return lesson(/green/.test(prompt) && !/How plants make food/.test(prompt.slice(0, 200)) ? "Why leaves are green" : "How plants make food", "plants make food from light");
    },
  };
};
