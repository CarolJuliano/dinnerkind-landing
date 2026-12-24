from base import *

S(1,'Bought for one recipe',[
 H('6 things in your fridge you bought for <em>one recipe</em>','Be honest. How many do you have?','fridge:2'),
 I(1,'Fresh cilantro','The recipe needed 2 tablespoons. The store sold you a whole bunch.','cilantro:1'),
 I(2,'Half a bag of spinach','One cup went in the salad. The rest is slowly turning to slime.','spinach:8'),
 I(3,'Heavy cream','Opened for one pasta night. Now it\'s counting down.','creampasta:3'),
 I(4,'Two-thirds of the celery','Two stalks went in the soup. The other six are going soft.','celery:1'),
 I(5,'Half a lemon','Squeezed once, wrapped in plastic, forgotten by Thursday.','lemon:6'),
 I(6,'Half a red onion','It\'s in the back. You\'ll find it next month.','onion:1'),
 T('The fix: dinners that <em>share groceries</em>','The spinach you open for Sunday\'s salad goes into Tuesday\'s frittata, within 2 days, while it\'s still fresh.','frittata:1'),
 C()],
 'Which one is in your fridge right now? Dinnerkind plans dinners that share groceries, so the rest gets used within 2 days.',
 '6 things in your fridge you bought for one recipe')

S(2,'Grocery mistakes',[
 H('5 grocery mistakes that <em>quietly waste</em> your money','How many are you making?','cart:2'),
 I(1,'Shopping without a dinner plan','You buy "maybe" food. Maybe food goes bad.','storeproduce:1'),
 I(2,'Picking 7 recipes that share nothing','7 recipes can mean 7 bunches of herbs, 7 half-used packs and a lot of waste.','herbs:6'),
 I(3,'Buying the big pack for one dinner','A whole bag of spinach for one cup. The rest is a countdown.','spinach:1'),
 I(4,'A list in random order','You zig-zag the store and walk back for the eggs. Twice.','grocerylist:2'),
 I(5,'Deciding dinner at 5&nbsp;PM','That\'s when takeout wins.','takeout:1'),
 P('One plan. One list, <em>sorted by aisle.</em>','Groceries you open get used again within 2 days.','groceries-2.jpg','salmon:0'),
 C()],
 'Guilty of #2? Recipes that share nothing mean buying more than you use. Dinnerkind plans 7 dinners that share groceries, on one list sorted by aisle.',
 '5 grocery mistakes that quietly waste your money')

S(3,'Questions for the shopper',[
 H('3 <em>uncomfortable</em> questions to ask whoever does the grocery shopping','Send this to them.','cart:3'),
 I(1,'"Why do we have three half-used bags of spinach?"','','spinach:5'),
 I(2,'"Did you use the list, or did you just grab a few things?"','','grocerylist:3'),
 I(3,'"So... what are we actually having for dinner tonight?"','','plate:3'),
 T('If nobody can answer #3, you need a <em>plan</em>, not another trip to the store.','','planner:3'),
 P('Shop together from <em>one list</em>','You both see it. Check items off and it updates on both phones. Works between iPhone and Android.','groceries.jpg','market:1'),
 C()],
 'Tag the person who does the shopping in your house. Dinnerkind plans the week and gives you one shared grocery list.',
 '3 uncomfortable questions for whoever does the grocery shopping')

S(4,'The 2-day rule',[
 H('The <em>2-day rule</em> that keeps your groceries from going bad','Simple enough to start this week.','spinach:2'),
 T('The problem','You open fresh groceries for one dinner. The rest sits in the fridge until it\'s too late.','fridge:3'),
 T('The rule','Anything you open, plan to use again <b>within 2 days</b>.','feta:0'),
 T('What it looks like','Sunday: open the spinach for a salad. Tuesday: the rest goes in a frittata.','frittata:7'),
 T('Soft food first','Herbs, greens and fish early in the week. Sturdy food like carrots and potatoes later.','salmon:2'),
 P('Or let the app <em>plan it for you</em>','Every dinner shows what comes from an earlier one, like "From Sun: feta, dill, red onion."','this-week-2.jpg','pan:6'),
 C()],
 'Save this for your next grocery run. Dinnerkind plans your week around the 2-day rule, so what you open gets used while it\'s fresh.',
 'The 2-day rule that keeps groceries from going bad')

S(5,'Stop deciding at 5 PM',[
 H('Stop deciding dinner at <em>5&nbsp;PM.</em> Do this instead.','','fridge:0'),
 T('5&nbsp;PM is the worst time to decide','Everyone\'s hungry, you\'re tired, and the fridge has "nothing" in it.','emptyfridge:1'),
 I(1,'Decide once a week','Pick all 7 dinners on the same day.','planner:2'),
 I(2,'Shop once, from one list','No "quick" trip on Wednesday.','grocerybags:4'),
 I(3,'Keep busy nights to about 40 minutes','Save the big recipes for the weekend.','stirfry:3'),
 I(4,'Plan a night off','Eating out Friday? Skip that night so nothing goes to waste.','takeout:2'),
 P('Or answer <em>2 questions</em> and get 7 dinners','How many people you cook for, and any diet. Dinnerkind plans the rest.','first-week.jpg','tacos:2'),
 C()],
 'What time does "what\'s for dinner?" start in your house? Dinnerkind plans 7 dinners in one go, most ready in 40 minutes or less.',
 'Stop deciding dinner at 5 PM. Do this instead.')

S(6,'7 dinners 1 list',[
 H('What <em>7 dinners</em> on <em>1 grocery list</em> actually looks like','Swipe through a real week.','table:6'),
 P('Step 1: answer <em>2 questions</em>','How many people you cook for, and any diet or allergies. Your first week appears.','first-week.jpg','market:3'),
 P('Step 2: your week is <em>planned</em>','7 dinners, most ready in 40 minutes or less.','this-week.jpg','roastchicken:4'),
 P('Step 3: <em>one list</em>, sorted by aisle','Every ingredient for the week, merged into one list.','groceries.jpg','grocerybags:4'),
 P('Shared groceries are <em>marked</em>','"Used in 2 dinners," so nothing you buy is wasted.','groceries-2.jpg','herbs:8'),
 P('Step 4: cook <em>one step</em> at a time','Tap a timer. It keeps running while you move on.','cook-step2.jpg','pan:7'),
 C('Your week, planned. Your list, sorted. <em>Less food wasted.</em>',screen='recipe.jpg')],
 'This is a full week of dinners from one grocery list. Want to see a vegetarian week next?',
 'What 7 dinners on 1 grocery list actually looks like')

S(7,'Dinner confessions',[
 H('5 dinner <em>confessions</em> every busy parent has','Number 3 is way too real.','pizza:6'),
 I(1,'"Cereal has counted as dinner."','More than once.','cerealmilk:3'),
 I(2,'"I buy cilantro every week."','I have used it maybe once.','cilantro:4'),
 I(3,'"I opened the fridge, stared, closed it, and ordered pizza."','','fridge:7'),
 I(4,'"I went to the store for dinner stuff and came home with no dinner."','','cart:2'),
 I(5,'"What\'s for dinner?" is my least favorite question.','','plate:4'),
 T('You\'re not bad at dinner','You\'re just deciding it from scratch every single night.','curry:1'),
 C('Dinnerkind <em>decides for you</em>: 7 dinners and one grocery list.')],
 'Which one are you? Be honest in the comments. Dinnerkind plans the week so you don\'t have to decide every night.',
 '5 dinner confessions every busy parent has')

S(8,'Weird dinner habits',[
 H('7 <em>weird</em> dinner habits that actually work','Busy parents, start with number 1.','board:4'),
 I(1,'Plan dinners that share groceries','Same feta, two dinners, two days apart.','feta:3'),
 I(2,'Change the servings for one night','Kids at Grandma\'s? Cook for 2 that night, and the list shrinks to match.','salmon:4'),
 I(3,'Plan a night off on purpose','Pizza Friday? Skip it so nothing gets bought for it.','pizza:0'),
 I(4,'Sort your list by aisle','Produce, meat, dairy. No walking back.','storeproduce:7'),
 I(5,'Give dinners a thumbs down','If the kids hated it, it never comes back.','lasagna:0'),
 I(6,'Start the timer and walk away','Move on to the next step while it runs.','timer:4'),
 I(7,'Swap one ingredient everywhere','Not a goat cheese family? Swap it for feta in every dinner at once.','feta:9'),
 C('Dinnerkind does <em>all 7</em> for you, from one grocery list.')],
 'Which habit are you trying first? Dinnerkind builds all 7 into one weekly plan.',
 '7 weird dinner habits that actually work')

S(9,'Dinner in 40 minutes',[
 H('5 ways to get dinner on the table in <em>40 minutes</em>','For the nights you have nothing left.','pan:4'),
 I(1,'Know what you\'re making before you get home','No standing at the fridge.','planner:5'),
 I(2,'Have every ingredient already bought','One list, one trip, no missing onion.','grocerybags:0'),
 I(3,'Start the longest step first','Oven, water, rice. Then chop.','soup:2'),
 I(4,'Use one pan when you can','Less to clean means dinner ends sooner.','sheetpan:5'),
 P('5. Follow <em>one step</em> at a time','No rereading the whole recipe with sauce on your hands.','cook-step1.jpg','board:3'),
 C('Most Dinnerkind dinners are ready in <em>40 minutes or less.</em>')],
 'Save this for a busy weeknight. What\'s your go-to 40-minute dinner?',
 '5 ways to get dinner on the table in 40 minutes')

S(10,'Fridge on Friday',[
 H('Your fridge on Friday: <em>with a plan</em> vs. without','','fridge:5'),
 T('Without a plan','Half a bag of spinach, forgotten in the drawer.','spinach:9'),
 T('Without a plan','A whole bunch of herbs, bought Sunday, used once.','cilantro:0'),
 T('Without a plan','A "quick" second trip to the store on Wednesday.','cart:3'),
 T('<em>With</em> a plan that shares groceries','The spinach went into Tuesday\'s frittata.','frittata:1'),
 T('<em>With</em> a plan that shares groceries','The cilantro was in two dinners, two days apart.','tacos:0'),
 T('<em>With</em> a plan that shares groceries','One trip. One list. Done.','grocerybags:4'),
 C()],
 'Which fridge is yours this week? No judgment. Dinnerkind plans dinners that share groceries, so less goes bad.',
 'Your fridge on Friday: with a plan vs. without')
