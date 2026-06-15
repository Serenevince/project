// ── SHARED NAV RENDERER ──
function renderNav(activePage) {
  const pages = [
    { href: 'index.html',    label: '🥗 Meal Planner' },
    { href: 'grocery.html',  label: '🛒 Grocery List' },
    { href: 'calories.html', label: '🧮 Calorie Calc' },
    { href: 'weekly.html',   label: '📅 Weekly Plan' },
    { href: 'dark.html',     label: '🌙 Dark Mode' },
    { href: 'print.html',    label: '🖨️ Print Plan' },
  ];
  const links = pages.map(p =>
    `<a href="${p.href}" class="${p.href === activePage ? 'active' : ''}">${p.label}</a>`
  ).join('');
  document.getElementById('nav-links').innerHTML = links + `<a href="#" class="nav-cta">Get Pro</a>`;
}

// ── MEAL DATABASE ──
const mealDB = {
  Balanced: {
    Breakfast: [
      { name: 'Oats with banana & honey', desc: 'Rolled oats cooked in milk, topped with sliced banana, a drizzle of honey, and a sprinkle of chia seeds.', calories: 380, carbs: 65, protein: 12, fat: 8, ingredients: ['Rolled oats','Milk','Banana','Honey','Chia seeds'] },
      { name: 'Scrambled eggs on whole-grain toast', desc: 'Three eggs scrambled with butter, served on two slices of whole-grain toast with sliced avocado.', calories: 420, carbs: 32, protein: 24, fat: 22, ingredients: ['Eggs','Butter','Whole-grain bread','Avocado','Salt','Pepper'] },
    ],
    'Morning snack': [
      { name: 'Greek yogurt with mixed berries', desc: 'Full-fat Greek yogurt topped with fresh strawberries, blueberries, and a handful of walnuts.', calories: 210, carbs: 20, protein: 14, fat: 8, ingredients: ['Greek yogurt','Strawberries','Blueberries','Walnuts'] },
      { name: 'Apple with almond butter', desc: 'One medium apple, sliced, served with two tablespoons of natural almond butter.', calories: 190, carbs: 26, protein: 5, fat: 9, ingredients: ['Apple','Almond butter'] },
    ],
    Lunch: [
      { name: 'Grilled chicken & quinoa bowl', desc: 'Grilled chicken breast over fluffy quinoa with roasted red peppers, cucumber, cherry tomatoes, and lemon-herb dressing.', calories: 520, carbs: 48, protein: 45, fat: 12, ingredients: ['Chicken breast','Quinoa','Red peppers','Cucumber','Cherry tomatoes','Lemon','Olive oil','Fresh herbs'] },
      { name: 'Tuna salad wrap', desc: 'Whole-wheat wrap filled with tuna, celery, red onion, light mayo, and mixed greens.', calories: 480, carbs: 40, protein: 38, fat: 14, ingredients: ['Canned tuna','Whole-wheat wrap','Celery','Red onion','Mayonnaise','Mixed greens'] },
    ],
    'Afternoon snack': [
      { name: 'Hummus with veggie sticks', desc: 'Three tablespoons of hummus served with carrot sticks, cucumber slices, and bell pepper strips.', calories: 160, carbs: 18, protein: 6, fat: 7, ingredients: ['Hummus','Carrots','Cucumber','Bell pepper'] },
      { name: 'Cottage cheese & pineapple', desc: 'Half cup low-fat cottage cheese with fresh pineapple chunks and a pinch of cinnamon.', calories: 175, carbs: 22, protein: 14, fat: 3, ingredients: ['Cottage cheese','Pineapple','Cinnamon'] },
    ],
    Dinner: [
      { name: 'Salmon with sweet potato & broccoli', desc: 'Baked salmon fillet seasoned with garlic and dill, served with roasted sweet potato wedges and steamed broccoli.', calories: 590, carbs: 45, protein: 48, fat: 18, ingredients: ['Salmon fillet','Sweet potato','Broccoli','Garlic','Dill','Olive oil','Lemon'] },
      { name: 'Beef stir-fry with brown rice', desc: 'Lean beef strips wok-fried with snap peas, bell peppers, and soy-ginger sauce, served over brown rice.', calories: 610, carbs: 62, protein: 42, fat: 16, ingredients: ['Lean beef','Brown rice','Snap peas','Bell peppers','Soy sauce','Ginger','Garlic','Sesame oil'] },
    ],
  },
  Keto: {
    Breakfast: [
      { name: 'Bacon & avocado egg cups', desc: 'Eggs baked inside avocado halves, wrapped with crispy bacon strips, seasoned with salt, pepper, and chilli flakes.', calories: 420, carbs: 6, protein: 22, fat: 36, ingredients: ['Eggs','Avocado','Bacon','Chilli flakes','Salt','Pepper'] },
      { name: 'Cream cheese omelette', desc: 'Three-egg omelette filled with cream cheese, spinach, and smoked salmon.', calories: 380, carbs: 3, protein: 26, fat: 30, ingredients: ['Eggs','Cream cheese','Spinach','Smoked salmon','Butter'] },
    ],
    'Morning snack': [
      { name: 'Macadamia nuts & cheddar', desc: 'A small handful of macadamia nuts paired with two slices of aged cheddar cheese.', calories: 240, carbs: 3, protein: 8, fat: 22, ingredients: ['Macadamia nuts','Cheddar cheese'] },
      { name: 'Pork rinds with guacamole', desc: 'Light and crispy pork rinds served with fresh guacamole made with avocado, lime, and cilantro.', calories: 210, carbs: 2, protein: 10, fat: 18, ingredients: ['Pork rinds','Avocado','Lime','Cilantro','Salt'] },
    ],
    Lunch: [
      { name: 'Lettuce-wrap BLT burger', desc: 'Grass-fed beef patty with bacon, tomato, and mayo, wrapped in crisp butter lettuce leaves instead of a bun.', calories: 540, carbs: 5, protein: 38, fat: 42, ingredients: ['Beef mince','Bacon','Tomato','Mayonnaise','Butter lettuce'] },
      { name: 'Cauliflower chicken soup', desc: 'Creamy soup made with chicken thighs, cauliflower, heavy cream, garlic, and fresh thyme.', calories: 480, carbs: 8, protein: 35, fat: 35, ingredients: ['Chicken thighs','Cauliflower','Heavy cream','Garlic','Thyme','Chicken stock'] },
    ],
    'Afternoon snack': [
      { name: 'Celery with cream cheese', desc: 'Fresh celery stalks filled with herbed cream cheese and topped with everything bagel seasoning.', calories: 150, carbs: 3, protein: 4, fat: 14, ingredients: ['Celery','Cream cheese','Everything bagel seasoning'] },
    ],
    Dinner: [
      { name: 'Ribeye steak with asparagus', desc: 'Pan-seared ribeye cooked in butter and rosemary, served alongside roasted asparagus spears and a lemon butter sauce.', calories: 680, carbs: 6, protein: 52, fat: 50, ingredients: ['Ribeye steak','Asparagus','Butter','Rosemary','Garlic','Lemon'] },
      { name: 'Garlic butter shrimp zoodles', desc: 'Jumbo shrimp sautéed in garlic butter over spiralized zucchini noodles, finished with parmesan and fresh parsley.', calories: 420, carbs: 8, protein: 40, fat: 26, ingredients: ['Shrimp','Zucchini','Butter','Garlic','Parmesan','Parsley','Olive oil'] },
    ],
  },
  Mediterranean: {
    Breakfast: [
      { name: 'Shakshuka with feta', desc: 'Eggs poached in a spiced tomato and pepper sauce, finished with crumbled feta and fresh herbs, served with crusty bread.', calories: 400, carbs: 35, protein: 20, fat: 20, ingredients: ['Eggs','Canned tomatoes','Red pepper','Feta cheese','Onion','Garlic','Cumin','Paprika','Sourdough bread','Fresh herbs'] },
      { name: "Labneh toast with za'atar", desc: "Thick strained yogurt spread on sourdough toast, drizzled with olive oil, dusted with za'atar, and topped with cucumber.", calories: 340, carbs: 38, protein: 15, fat: 14, ingredients: ['Labneh','Sourdough bread','Za\'atar','Olive oil','Cucumber'] },
    ],
    Lunch: [
      { name: 'Greek salad with grilled halloumi', desc: 'Tomatoes, cucumber, Kalamata olives, red onion, and grilled halloumi with a generous pour of extra-virgin olive oil and oregano.', calories: 480, carbs: 18, protein: 22, fat: 38, ingredients: ['Halloumi','Tomatoes','Cucumber','Kalamata olives','Red onion','Olive oil','Oregano'] },
      { name: 'Chicken shawarma bowl', desc: 'Spiced chicken thighs over herbed rice with tabbouleh, hummus, pickled turnips, and garlic sauce.', calories: 560, carbs: 52, protein: 40, fat: 20, ingredients: ['Chicken thighs','Basmati rice','Hummus','Parsley','Bulgur wheat','Tomatoes','Lemon','Garlic','Yogurt'] },
    ],
    Dinner: [
      { name: 'Lemon herb sea bass', desc: 'Pan-roasted sea bass with a caper-lemon sauce, served over warm white bean ragout with wilted spinach.', calories: 520, carbs: 28, protein: 48, fat: 22, ingredients: ['Sea bass fillet','White beans','Spinach','Capers','Lemon','Olive oil','Garlic','Fresh herbs'] },
      { name: 'Lamb kofta with couscous', desc: 'Grilled lamb kofta skewers with a mint-yogurt dip, served alongside fluffy couscous and a roasted red pepper salad.', calories: 600, carbs: 45, protein: 42, fat: 26, ingredients: ['Lamb mince','Couscous','Red pepper','Mint','Yogurt','Onion','Cumin','Coriander','Garlic'] },
    ],
  },
  Paleo: {
    Breakfast: [
      { name: 'Sweet potato hash with eggs', desc: 'Diced sweet potato pan-fried with bell peppers, onions, and turkey sausage, topped with two fried eggs.', calories: 430, carbs: 38, protein: 28, fat: 18, ingredients: ['Sweet potato','Eggs','Turkey sausage','Bell pepper','Onion','Olive oil','Paprika'] },
    ],
    Lunch: [
      { name: 'Grilled chicken & mango salad', desc: 'Sliced grilled chicken breast over mixed greens with fresh mango, red onion, toasted coconut, and a lime-avocado dressing.', calories: 490, carbs: 32, protein: 40, fat: 20, ingredients: ['Chicken breast','Mixed greens','Mango','Red onion','Coconut flakes','Avocado','Lime'] },
    ],
    Dinner: [
      { name: 'Bison burger with roasted veg', desc: 'Bison patty seasoned with garlic and herbs, served with roasted Brussels sprouts, carrots, and a herb aioli.', calories: 580, carbs: 24, protein: 48, fat: 32, ingredients: ['Bison mince','Brussels sprouts','Carrots','Garlic','Fresh herbs','Olive oil','Eggs'] },
    ],
  },
  Vegan: {
    Breakfast: [
      { name: 'Smoothie bowl', desc: 'Blended acai, frozen banana, and mixed berries, topped with granola, hemp seeds, sliced kiwi, and almond butter.', calories: 420, carbs: 70, protein: 10, fat: 12, ingredients: ['Acai powder','Frozen banana','Mixed berries','Granola','Hemp seeds','Kiwi','Almond butter'] },
      { name: 'Tofu scramble & toast', desc: 'Crumbled silken tofu cooked with turmeric, nutritional yeast, spinach, and tomatoes, served on multigrain toast.', calories: 380, carbs: 36, protein: 22, fat: 14, ingredients: ['Silken tofu','Nutritional yeast','Spinach','Cherry tomatoes','Turmeric','Multigrain bread','Olive oil'] },
    ],
    Lunch: [
      { name: 'Lentil & roasted veggie wrap', desc: 'Spiced red lentils with roasted courgette, aubergine, and harissa, rolled in a whole-wheat wrap with cashew cream.', calories: 520, carbs: 72, protein: 22, fat: 14, ingredients: ['Red lentils','Courgette','Aubergine','Harissa','Whole-wheat wrap','Cashews','Lemon','Garlic'] },
      { name: 'Buddha bowl', desc: 'Falafel over brown rice with roasted chickpeas, shredded red cabbage, cucumber, and tahini drizzle.', calories: 560, carbs: 80, protein: 18, fat: 18, ingredients: ['Falafel','Brown rice','Chickpeas','Red cabbage','Cucumber','Tahini','Lemon','Garlic'] },
    ],
    'Afternoon snack': [
      { name: 'Edamame with sea salt', desc: 'Steamed edamame pods, generously salted with flaky sea salt and a squeeze of lemon.', calories: 180, carbs: 14, protein: 14, fat: 6, ingredients: ['Edamame','Sea salt','Lemon'] },
    ],
    Dinner: [
      { name: 'Mushroom & black bean tacos', desc: 'Sautéed portobello mushrooms and spiced black beans in corn tortillas with pico de gallo, avocado, and lime crema.', calories: 540, carbs: 72, protein: 18, fat: 20, ingredients: ['Portobello mushrooms','Black beans','Corn tortillas','Tomatoes','Avocado','Lime','Coriander','Coconut yogurt'] },
      { name: 'Thai green curry with tofu', desc: 'Extra-firm tofu and mixed vegetables simmered in coconut milk green curry, served over jasmine rice with fresh basil.', calories: 580, carbs: 68, protein: 20, fat: 24, ingredients: ['Firm tofu','Coconut milk','Green curry paste','Jasmine rice','Mixed vegetables','Fresh basil','Lime'] },
    ],
  },
  Vegetarian: {
    Breakfast: [
      { name: 'Bircher muesli', desc: 'Rolled oats soaked overnight in apple juice and milk, mixed with grated apple, toasted almonds, and cinnamon.', calories: 390, carbs: 62, protein: 12, fat: 10, ingredients: ['Rolled oats','Apple juice','Milk','Apple','Almonds','Cinnamon','Honey'] },
      { name: 'Poached eggs & avocado toast', desc: 'Two poached eggs on sourdough toast with smashed avocado, cherry tomatoes, chilli flakes, and microgreens.', calories: 420, carbs: 34, protein: 20, fat: 22, ingredients: ['Eggs','Sourdough bread','Avocado','Cherry tomatoes','Chilli flakes','Microgreens','Lemon'] },
    ],
    Lunch: [
      { name: 'Caprese & pesto panini', desc: 'Pressed ciabatta filled with fresh mozzarella, tomato, basil pesto, and sun-dried tomatoes.', calories: 500, carbs: 46, protein: 22, fat: 26, ingredients: ['Ciabatta bread','Fresh mozzarella','Tomato','Basil pesto','Sun-dried tomatoes','Olive oil'] },
      { name: 'Roasted tomato soup with crusty bread', desc: 'Slow-roasted tomatoes blended into a silky soup with basil and cream, served with a thick slice of sourdough.', calories: 360, carbs: 48, protein: 10, fat: 14, ingredients: ['Tomatoes','Heavy cream','Basil','Garlic','Onion','Sourdough bread','Olive oil','Vegetable stock'] },
    ],
    Dinner: [
      { name: 'Mushroom risotto', desc: 'Arborio rice slow-cooked with a mix of wild mushrooms, white wine, shallots, and finished with parmesan and fresh thyme.', calories: 580, carbs: 72, protein: 18, fat: 20, ingredients: ['Arborio rice','Mixed mushrooms','White wine','Shallots','Parmesan','Butter','Thyme','Vegetable stock'] },
      { name: 'Paneer tikka masala', desc: 'Marinated paneer cubes in a rich tomato-cream sauce spiced with garam masala, served with basmati rice and warm naan.', calories: 620, carbs: 64, protein: 26, fat: 28, ingredients: ['Paneer','Basmati rice','Naan bread','Canned tomatoes','Heavy cream','Onion','Garlic','Ginger','Garam masala','Cumin'] },
    ],
  },
};

const mealSlots = {
  2: ['Lunch', 'Dinner'],
  3: ['Breakfast', 'Lunch', 'Dinner'],
  4: ['Breakfast', 'Lunch', 'Afternoon snack', 'Dinner'],
  5: ['Breakfast', 'Morning snack', 'Lunch', 'Afternoon snack', 'Dinner'],
};

// ── INGREDIENT CATEGORY MAP ──
const ingredientCategories = {
  Produce: ['banana','apple','avocado','tomatoes','cherry tomatoes','cucumber','carrot','carrots','bell pepper','red pepper','bell peppers','spinach','broccoli','sweet potato','asparagus','zucchini','courgette','aubergine','kiwi','mango','mixed greens','lettuce','red cabbage','brussels sprouts','celery','shallots','onion','red onion','garlic','ginger','lemon','lime','parsley','cilantro','basil','thyme','rosemary','fresh herbs','dill','microgreens','mixed berries','strawberries','blueberries','edamame','snap peas','pineapple'],
  Protein: ['chicken breast','chicken thighs','salmon fillet','beef mince','lean beef','tuna','canned tuna','eggs','shrimp','sea bass fillet','bison mince','turkey sausage','lamb mince','bacon','smoked salmon','pork rinds','paneer','tofu','firm tofu','silken tofu','falafel','black beans','chickpeas','red lentils','white beans'],
  Dairy: ['milk','butter','cream cheese','greek yogurt','yogurt','heavy cream','parmesan','feta cheese','cheddar cheese','mozzarella','fresh mozzarella','labneh','cottage cheese','coconut yogurt'],
  Pantry: ['rolled oats','quinoa','brown rice','basmati rice','jasmine rice','arborio rice','couscous','bulgur wheat','whole-grain bread','sourdough bread','multigrain bread','ciabatta bread','whole-wheat wrap','corn tortillas','naan bread','olive oil','soy sauce','honey','almond butter','hummus','tahini','basil pesto','harissa','green curry paste','coconut milk','mayonnaise','white wine','vegetable stock','chicken stock','canned tomatoes','sun-dried tomatoes','capers','kalamata olives','nutritional yeast','chia seeds','hemp seeds','granola','almonds','walnuts','macadamia nuts','coconut flakes','cashews','acai powder','everything bagel seasoning','za\'atar','cumin','paprika','turmeric','coriander','garam masala','chilli flakes','salt','pepper','sesame oil','apple juice'],
};

function categorizeIngredient(item) {
  const lower = item.toLowerCase();
  for (const [cat, list] of Object.entries(ingredientCategories)) {
    if (list.some(k => lower.includes(k) || k.includes(lower))) return cat;
  }
  return 'Pantry';
}

// ── GENERATE PLAN ──
function generatePlan(diet, calGoal, slotCount) {
  const slots = mealSlots[slotCount];
  const dietData = mealDB[diet] || mealDB['Balanced'];
  const fallback = mealDB['Balanced'];
  const perMeal = Math.round(calGoal / slots.length);

  return slots.map(slot => {
    const pool = (dietData[slot] && dietData[slot].length) ? dietData[slot] : (fallback[slot] || fallback['Lunch']);
    const base = pool[Math.floor(Math.random() * pool.length)];
    const scale = perMeal / base.calories;
    return {
      type: slot,
      name: base.name,
      desc: base.desc,
      calories: Math.round(base.calories * scale),
      carbs: Math.round(base.carbs * scale),
      protein: Math.round(base.protein * scale),
      fat: Math.round(base.fat * scale),
      ingredients: base.ingredients || [],
    };
  });
}

// ── MACRO PERCENTS BY DIET ──
function macroPcts(diet) {
  const map = {
    Balanced:      { c: 0.50, p: 0.25, f: 0.25 },
    Keto:          { c: 0.05, p: 0.25, f: 0.70 },
    Mediterranean: { c: 0.45, p: 0.20, f: 0.35 },
    Paleo:         { c: 0.30, p: 0.35, f: 0.35 },
    Vegan:         { c: 0.60, p: 0.15, f: 0.25 },
    Vegetarian:    { c: 0.55, p: 0.18, f: 0.27 },
  };
  return map[diet] || map['Balanced'];
}

// ── SAVE / LOAD PLAN from sessionStorage ──
function savePlan(plan, meta) {
  sessionStorage.setItem('nutriplan_plan', JSON.stringify(plan));
  sessionStorage.setItem('nutriplan_meta', JSON.stringify(meta));
}

function loadPlan() {
  try {
    const plan = JSON.parse(sessionStorage.getItem('nutriplan_plan'));
    const meta = JSON.parse(sessionStorage.getItem('nutriplan_meta'));
    return { plan, meta };
  } catch { return { plan: null, meta: null }; }
}

// ── APPLY SAVED APPEARANCE on every page load ──
(function() {
  const dark = localStorage.getItem('nutriplan_dark') === 'true';
  if (dark) document.documentElement.classList.add('dark');
  const accent = JSON.parse(localStorage.getItem('nutriplan_accent') || 'null');
  if (accent) {
    document.documentElement.style.setProperty('--green', accent.color);
    document.documentElement.style.setProperty('--green-bg', accent.light);
  }
})();
