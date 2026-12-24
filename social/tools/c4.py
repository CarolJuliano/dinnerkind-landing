from base import *
# 59-76

S(59,'Carrots two ways',[
 H('One bag of carrots. <em>Two dinners.</em>','And no bendy carrots in the drawer.','carrots:0'),
 T('Dinner 1','Roast them on a sheet pan next to chicken or sausage.','sheetpan:3'),
 T('Dinner 2','Slice the rest into a stir-fry or a soup.','stirfry:2'),
 T('Keep them crisp','Cut the green tops off, then store carrots in the fridge drawer.','carrots:4'),
 P('Planned for you','Dinnerkind plans dinners that share groceries within 2 days.','this-week-2.jpg','carrots:3'),
 C()],
 'Do your carrots go bendy before you use them? Save this.',
 'One bag of carrots, two dinners')

S(60,'Broccoli two ways',[
 H('One head of broccoli. <em>Two dinners.</em>','','broccoli:2'),
 T('Dinner 1','Florets in a stir-fry or roasted on a sheet pan.','stirfry:8'),
 T('Dinner 2','The rest in a pasta, a frittata or a rice bowl.','ricebowl:3'),
 T('Don\'t toss the stem','Peel it, slice it thin and cook it with the florets.','broccoli:1'),
 T('Use it within a few days','Broccoli turns yellow fast. Plan it early in the week.','broccoli:4'),
 C()],
 'Team florets or team stems? Tell us below.',
 'One head of broccoli, two dinners')

S(61,'Roast chicken two ways',[
 H('One roast chicken. <em>Two dinners.</em>','','roastchicken:4'),
 T('Dinner 1','Roast chicken with potatoes or a salad.','roastchicken:6'),
 T('Dinner 2','The rest goes into fried rice, tacos or a soup.','friedrice:3'),
 T('Save the rest right','Pull the meat off the bones, refrigerate it and use it within 3 to 4 days.','roastchicken:9'),
 P('Planned for you','Dinnerkind plans dinners that share groceries within 2 days.','this-week-2.jpg','roastchicken:0'),
 C()],
 'What do you make with leftover chicken? Tell us below.',
 'One roast chicken, two dinners')

S(62,'Dinner excuses',[
 H('Dinner excuses, <em>ranked</em>','','takeout:2'),
 I(5,'"I\'m not even that hungry."','','plate:2'),
 I(4,'"We\'ll just have cereal."','','cerealmilk:3'),
 I(3,'"I don\'t feel like cooking what we have."','','fridge:2'),
 I(2,'"I forgot to take the chicken out."','','chicken:3'),
 I(1,'"I don\'t know what to make."','The most common one in every house.','timer:1'),
 T('Fix #1 <em>once a week</em>','Decide all 7 dinners before Monday.','planner:5'),
 C()],
 'Which excuse did you use this week? Be honest.',
 'Dinner excuses, ranked')

S(63,'Nobody tells you',[
 H('Things nobody tells you about <em>planning dinner</em>','','planner:7'),
 I(1,'Deciding takes more energy than cooking','','timer:1'),
 I(2,'The list matters more than the recipes','','grocerylist:4'),
 I(3,'Simple dinners count','Tacos on a Tuesday is a win.','tacos:0'),
 I(4,'Fresh food needs a plan','Or it ends up in the trash.','wilted:2'),
 I(5,'A night off is part of the plan','','pizza:0'),
 C()],
 'Which one is true in your house?',
 'Things nobody tells you about planning dinner')

S(64,'Pantry staples',[
 H('5 pantry staples that <em>save weeknights</em>','','pantry:6'),
 I(1,'Rice','Bowls, fried rice, a side for anything.','rice:1'),
 I(2,'Pasta','Dinner in one pot when the week gets busy.','tomatopasta:2'),
 I(3,'Canned beans','Tacos, chili, soups, bowls.','blackbeans:2'),
 I(4,'Garlic','It makes almost everything taste better.','garlic:1'),
 I(5,'Chickpeas','Roast them, toss them in a curry, add them to a salad.','chickpea:2'),
 C()],
 'What\'s the one pantry item you always keep? Tell us below.',
 '5 pantry staples that save weeknights')

S(65,'Two phones one list',[
 H('Two phones. <em>One grocery list.</em>','','grocerylist:2'),
 T('The old way','Screenshots, texts, and "did you get milk?"','cerealmilk:2'),
 P('Send the list','Tap "Send the List to Someone."','this-week.jpg','grocerybags:4'),
 T('Shop together','You both see the same list.','cart:3'),
 T('iPhone and Android','It works between both.','storeproduce:3'),
 C()],
 'Who does the shopping in your house? Tag them.',
 'Two phones, one grocery list')

S(66,'Sunday vs Thursday',[
 H('Sunday me vs. <em>Thursday me</em>','','planner:2'),
 T('Sunday me','"This week I\'m cooking every night."','board:3'),
 T('Thursday me','"Is cereal dinner?"','cerealmilk:7'),
 T('Sunday me','Bought a whole bag of fresh produce.','storeproduce:3'),
 T('Thursday me','Found it in the back of the fridge. RIP.','rotten:6'),
 T('Help Thursday me','Plan quick dinners late in the week. Use soft groceries first.','pan:6'),
 C()],
 'Which one are you right now?',
 'Sunday me vs. Thursday me')

S(67,'Garlic',[
 H('Garlic: <em>3 things</em> worth knowing','','garlic:2'),
 I(1,'Store it dry and airy','A cool, dark spot. Not the fridge.','garlic:5'),
 I(2,'A whole head goes further than you think','Plan it across a few dinners.','garlic:7'),
 I(3,'Sprouted? Still usable','Cut out the green center if it tastes bitter.','garlic:4'),
 C()],
 'How much garlic is "one clove" in your house? Be honest.',
 'Garlic: 3 things worth knowing')

S(68,'Cooking for one',[
 H('Cooking for one, <em>without</em> a fridge full of leftovers','','plate:4'),
 T('Set servings to 1','Recipes and the grocery list match.','plate:3'),
 T('Buy smaller packs','Only what the week\'s dinners need.','storeproduce:1'),
 T('Share groceries across nights','Half an onion Monday, the other half Wednesday.','board:2'),
 T('Skip nights you\'re out','No groceries bought for them.','takeout:2'),
 C('Dinnerkind plans for <em>1 to 24 people</em>.')],
 'Cooking for one? Save this.',
 'Cooking for one without a fridge full of leftovers')

S(69,'Soup night',[
 H('Why every week needs a <em>soup night</em>','','soup:9'),
 I(1,'It uses up the vegetables','Carrots, celery, onions, greens.','celery:0'),
 I(2,'It\'s one pot','Less to clean.','soup:2'),
 I(3,'It\'s easy to stretch','Add beans or rice.','blackbeans:4'),
 I(4,'It\'s perfect for cold weeknights','','soup:8'),
 C()],
 'What\'s your favorite soup? Tell us below.',
 'Why every week needs a soup night')

S(70,'Frittata',[
 H('The dinner that <em>uses up</em> almost anything','','frittata:7'),
 T('A frittata','Eggs plus whatever is left in the fridge.','eggs:2'),
 T('The rest of the spinach','In it goes.','spinach:3'),
 T('Half an onion, a pepper, some cheese','In they go too.','board:4'),
 T('Into the oven','Dinner, with nothing wasted.','frittata:0'),
 C()],
 'What would you put in yours?',
 'The dinner that uses up almost anything')

S(71,'January reset',[
 H('The January <em>dinner reset</em> in 4 steps','','planner:3'),
 I(1,'Clean out the fridge','Start the year with space.','fridge:6'),
 I(2,'Pick 7 dinners','Simple ones count.','sheetpan:6'),
 I(3,'Make one list','Sorted by aisle.','grocerylist:4'),
 I(4,'Shop once','Then cook from the plan.','grocerybags:0'),
 P('Or do it in <em>2 questions</em>','Dinnerkind plans 7 dinners and the list for you.','first-week.jpg','market:3'),
 C()],
 'Is this your year to plan dinners? Save this.',
 'The January dinner reset in 4 steps')

S(72,'Cart vs list',[
 H('What\'s on the list vs. <em>what\'s in the cart</em>','','cart:2'),
 T('On the list','Onions, chicken, rice.','grocerylist:3'),
 T('In the cart','Onions, chicken, rice...','cart:3'),
 T('...and','Cookies, a fancy cheese, a candle.','pantry:4'),
 T('Fewer extra trips','Fewer extras in the cart.','grocerybags:4'),
 C()],
 'What always sneaks into your cart?',
 'What\'s on the list vs. what\'s in the cart')

S(73,'How Dinnerkind plans',[
 H('How Dinnerkind plans your week, <em>step by step</em>','','board:3'),
 P('Answer 2 questions','How many people, and any diet or allergies.','first-week.jpg','market:3'),
 P('Get 7 dinners','Picked to share groceries within 2 days.','this-week.jpg','roastchicken:4'),
 P('Get one list','Every ingredient for the week, sorted by aisle.','groceries.jpg','market:6'),
 P('Cook one step at a time','Big text, timers in the step.','cook-step2.jpg','pan:7'),
 C()],
 'Want to see your first week? It takes 2 questions.',
 'How Dinnerkind plans your week, step by step')

S(74,'Avocado',[
 H('Avocados: <em>ripe for one day</em>, then gone','','avocado:1'),
 T('Buy them firm','Let them ripen on the counter.','avocado:9'),
 T('Ripe? Into the fridge','It slows them down for a few days.','avocado:0'),
 T('Plan the night you\'ll use them','Tacos, rice bowls or salads.','tacos:4'),
 T('Half left?','Leave the pit in, cover it and use it the next day.','avocado:7'),
 C()],
 'How many avocados have you lost this month?',
 'Avocados: ripe for one day, then gone')

S(75,'Screen stays on',[
 H('Raw chicken hands. <em>Phone screen went dark.</em>','We fixed that.','chicken:3'),
 P('Screen stays on while you cook','In Cook Mode, the screen stays on.','cook-step2.jpg','pan:4'),
 P('One step at a time','Big text you can read from the counter.','cook-step1.jpg','board:4'),
 T('Timers in the step','Tap Start right in the step.','timer:8'),
 C('Dinnerkind: 7 dinners, one list, and <em>one step at a time.</em>',screen='recipe.jpg')],
 'Who else has unlocked their phone with their elbow?',
 'Raw chicken hands, phone screen went dark')

S(76,'Shopping list order',[
 H('Why the <em>order</em> of your grocery list matters','','storeproduce:6'),
 T('Random order','You walk back and forth across the store.','cart:2'),
 T('Sorted by aisle','Produce, meat, dairy, pantry. One pass.','storeproduce:7'),
 T('Less time in the store','And fewer things you didn\'t plan to buy.','grocerybags:0'),
 P('Sorted for you','Dinnerkind sorts the week\'s list by aisle.','groceries.jpg','market:1'),
 C()],
 'Do you sort your list, or zigzag the store?',
 'Why the order of your grocery list matters')
