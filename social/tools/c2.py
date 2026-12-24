from base import *
# 11-30

S(11,'One bag of spinach',[
 H('One bag of spinach. <em>Two dinners.</em> Zero slime.','Here\'s how the week works.','spinach:3'),
 T('Sunday','Open the bag for a big salad. Use about half.','spinach:5'),
 T('The rest','Don\'t let it sit in the drawer. It already has a job.','fridgeveg:1'),
 T('Tuesday','The other half goes into a frittata. Spinach wilts down a lot when it cooks.','frittata:6'),
 T('Why it works','The second dinner is planned <b>before</b> you shop, so the bag is used while it\'s fresh.','storeproduce:3'),
 P('Dinnerkind <em>plans it this way</em>','Groceries you open get used again within 2 days.','groceries-2.jpg','spinach:1'),
 C()],
 'How many bags of spinach have you thrown out this year? Dinnerkind plans a second dinner for the rest of the bag.',
 'One bag of spinach, two dinners, zero slime')

S(12,'Cilantro three ways',[
 H('You bought cilantro for <em>one taco night.</em> Here are 3 more ways to use it.','','cilantro:6'),
 I(1,'Tacos','The reason you bought it. Chop it with onion and lime.','tacos:3'),
 I(2,'Fried rice','Stir a handful in right at the end.','friedrice:1'),
 I(3,'Rice bowls','Chopped over rice, beans and a squeeze of lemon.','ricebowl:3'),
 I(4,'Chili','A handful on top makes it taste fresh.','chili:9'),
 T('The trick','Plan the next cilantro dinner <b>before</b> you buy the bunch.','cilantro:7'),
 C()],
 'Do you love cilantro or hate it? Dinnerkind plans dinners that use the whole bunch, not just 2 tablespoons.',
 '4 ways to use the whole bunch of cilantro')

S(13,'Groceries that go bad fastest',[
 H('5 groceries that <em>go bad fastest</em>, and how to plan around them','Save this before your next shop.','storeproduce:6'),
 I(1,'Fresh herbs','Cilantro, dill, basil. Plan them for early in the week.','herbbunch:3'),
 I(2,'Bagged greens','Spinach and salad mix. Use the bag in two dinners close together.','spinach:2'),
 I(3,'Fish','Cook it the day you buy it or the next day.','salmon:6'),
 I(4,'Avocados','Buy them firm if dinner is later in the week.','avocado:3'),
 I(5,'Fresh bread','Freeze half if you won\'t finish it in a few days.','bread:3'),
 T('Sturdy food goes <em>later</em> in the week','Carrots, potatoes, onions, cabbage and canned beans can wait.','carrots:2'),
 C()],
 'Which one goes bad first in your fridge? Dinnerkind plans the week so the soft stuff gets used early.',
 '5 groceries that go bad fastest and how to plan around them')

S(14,'Busy parent dinners 40 min',[
 H('5 dinners for busy parents, <em>ready in 50 minutes or less</em>','Real dinners from the Dinnerkind app.','sheetpan:4'),
 I(1,'Honey Mustard Salmon with Green Beans','25 minutes.','salmon:9'),
 I(2,'Garlic Lemon Shrimp with Broccoli','30 minutes.','shrimp:6'),
 I(3,'Beef and Broccoli Stir-Fry','35 minutes.','stirfry:0'),
 I(4,'One-Pot Turkey and Bean Chili','40 minutes.','chili:9'),
 I(5,'Sheet-Pan Lemon Herb Chicken and Potatoes','50 minutes, mostly hands-off in the oven.','roastchicken:4'),
 C('Get a week of dinners like these, with <em>one grocery list.</em>',screen='this-week.jpg')],
 'Which one would your family eat first? Save this for a busy week.',
 '5 dinners for busy parents, ready in 50 minutes or less')

S(15,'Beginner meal planning',[
 H('Meal planning for beginners, in <em>6 steps</em>','No spreadsheets. No prepping on Sunday.','planner:7'),
 I(1,'Count your nights','How many dinners will you cook at home this week?','table:6'),
 I(2,'Check what you have','Use the fridge first: half an onion, a lemon, some rice.','fridge:6'),
 I(3,'Pick dinners that share groceries','Same herbs, same greens, two dinners in a row.','herbs:5'),
 I(4,'Put soft food first','Fish and greens early. Sturdy food later.','salmon:2'),
 I(5,'Write one list','Sorted by store section, so you shop in one pass.','grocerylist:4'),
 I(6,'Shop once','And skip the "quick" Wednesday trip.','grocerybags:4'),
 P('Or do all 6 by answering <em>2 questions</em>','Dinnerkind plans the week and the list for you.','first-week.jpg','market:6'),
 C()],
 'Never planned a week of dinners before? Start here. Or let Dinnerkind do it in 2 questions.',
 'Meal planning for beginners in 6 steps')

S(16,'Meal planning mistakes',[
 H('7 meal planning mistakes <em>beginners</em> make','Number 4 is the big one.','planner:2'),
 I(1,'Planning 7 brand-new recipes','Mix in a few your family already likes.','plate:2'),
 I(2,'Picking long recipes for busy nights','Keep Tuesday simple.','pan:1'),
 I(3,'Forgetting nights you eat out','Skip them so you don\'t buy for them.','takeout:6'),
 I(4,'Recipes that share no ingredients','That\'s how half-used groceries pile up.','fridgeveg:3'),
 I(5,'Putting fish at the end of the week','Soft food first.','salmon:0'),
 I(6,'A list in random order','Sort it by aisle and shop once.','grocerylist:2'),
 I(7,'Giving up after one week','Week two is easier. You know what works.','board:2'),
 C()],
 'Which mistake have you made? We\'ve all done #4. Dinnerkind plans dinners that share groceries.',
 '7 meal planning mistakes beginners make')

S(17,'You dont need meal prep',[
 H('You don\'t need <em>meal prep.</em> You need a plan.','','board:0'),
 T('Meal prep','Cook everything on Sunday. Eat the same thing for 4 days.','plate:0'),
 T('A dinner plan','Know what you\'re cooking each night. Cook it fresh that night.','pan:6'),
 T('No Sunday marathon','Just a list and a week of dinners you already decided.','grocerylist:3'),
 T('Still less waste','Dinners that share groceries use up what you open.','herbs:7'),
 P('That\'s what <em>Dinnerkind</em> does','7 dinners, one list. Nothing to cook ahead.','this-week.jpg','tomatopasta:4'),
 C()],
 'Team meal prep or team plan? Tell us in the comments.',
 'You don\'t need meal prep, you need a plan')

S(18,'Picky eaters',[
 H('Planning dinner for <em>picky eaters</em> without cooking twice','','pizza:0'),
 I(1,'Start with dinners they already eat','Tacos, pasta, fried rice. Build from there.','tacos:4'),
 I(2,'Keep toppings separate','One dinner, everyone builds their own plate.','ricebowl:5'),
 I(3,'Add one new thing at a time','Next to a food they like.','plate:3'),
 I(4,'Thumbs down the flops','So they never show up again.','lasagna:2'),
 T('Mark foods to <em>avoid</em>','Tell Dinnerkind what your family won\'t eat, and it plans around it.','pan:4'),
 C()],
 'What\'s the one food your kid refuses? Dinnerkind plans around foods your family won\'t eat.',
 'Dinner for picky eaters without cooking twice')

S(19,'Cooking for two',[
 H('Cooking for <em>two?</em> Here\'s how to stop wasting half of everything.','','table:6'),
 I(1,'Set servings to 2','Recipes and the grocery list shrink to match.','plate:4'),
 I(2,'Share groceries across dinners','Half a bunch of herbs tonight, the other half Thursday.','herbbunch:1'),
 I(3,'Plan fewer nights','Eating out twice? Plan 5 dinners, not 7.','takeout:1'),
 I(4,'Buy loose produce','One onion, two carrots, not the whole bag.','storeproduce:8'),
 C('Dinnerkind plans for <em>1 to 24 people</em>, with one grocery list.')],
 'Cooking for 2? Save this. Dinnerkind lets you set servings from 1 to 24.',
 'Cooking for two without wasting half of everything')

S(20,'Grocery store red flags',[
 H('Grocery store <em>red flags</em> 🚩','How many do you do?','cart:2'),
 I(1,'"I\'ll know what I need when I see it."','','storeproduce:9'),
 I(2,'Shopping hungry at 6 PM','','pizza:6'),
 I(3,'Three different notes apps','One list per person, none of them complete.','grocerylist:2'),
 I(4,'Going back to produce twice','The list wasn\'t in aisle order.','market:7'),
 I(5,'Buying cilantro "just in case"','It never gets used.','cilantro:1'),
 T('Green flag ✅','One list, sorted by aisle, for dinners you already planned.','grocerybags:0'),
 C()],
 'Be honest. How many red flags? Dinnerkind gives you one list, sorted by aisle.',
 'Grocery store red flags')

S(21,'Lemon two dinners',[
 H('One lemon. <em>Two dinners.</em>','Stop finding dried-out lemon halves.','lemon:2'),
 T('Dinner 1','Garlic Lemon Shrimp with Broccoli. Half the lemon goes in the pan.','shrimp:6'),
 T('Dinner 2','A day or two later: a lemon dressing for a crispy chickpea salad.','chickpea:1'),
 T('Same idea, any ingredient','Plan the second use before you buy the first.','lemon:4'),
 P('Dinnerkind shows you <em>what\'s shared</em>','"Used in 2 dinners" right on the grocery list.','groceries-2.jpg','lemon:1'),
 C()],
 'Where do your lemon halves end up? Dinnerkind plans a second dinner for the rest.',
 'One lemon, two dinners')

S(22,'Shop together',[
 H('Stop texting <em>"what else do we need?"</em> from the store','','cart:3'),
 T('The old way','A photo of a paper list. Three texts. One missing onion.','grocerylist:3'),
 P('Shop together','Tap "Send the List to Someone." You both see the same list.','this-week.jpg','market:8'),
 P('Check it off','Items you check update on both phones.','groceries.jpg','storeproduce:1'),
 T('Works between iPhone and Android','No one has to switch phones.','grocerybags:4'),
 C()],
 'Who does the shopping in your house? Dinnerkind lets you share one live list.',
 'Stop texting "what else do we need?" from the store')

S(23,'Mental load questions',[
 H('The mental load of dinner, in <em>6 questions</em>','You answer these every single day.','fridge:8'),
 I(1,'"What are we having?"','','plate:2'),
 I(2,'"Do we have what we need?"','','fridge:2'),
 I(3,'"What\'s about to go bad?"','','fridgeveg:5'),
 I(4,'"Will the kids eat it?"','','pasta:0' if False else 'tomatopasta:6'),
 I(5,'"Is there time to make it?"','','timer:1'),
 I(6,'"What about tomorrow?"','','planner:3'),
 T('Answer them <em>once a week</em> instead of every night','','board:3'),
 C()],
 'Which question is the worst for you? Dinnerkind answers all 6 once a week.',
 'The mental load of dinner in 6 questions')

S(24,'Sort list like the store',[
 H('Sort your grocery list <em>like the store</em> and shop in one pass','','storeproduce:3'),
 I(1,'Produce','Usually first through the door.','market:1'),
 I(2,'Meat and fish','Along the back wall in a lot of stores.','chicken:3'),
 I(3,'Dairy and eggs','Often in the far corner.','eggs:0'),
 I(4,'Pantry','Rice, pasta, cans, spices.','pantry:3'),
 I(5,'Frozen','Last, so it stays cold.','cart:3'),
 P('Dinnerkind <em>sorts it for you</em>','Every ingredient for the week, grouped by aisle.','groceries.jpg','grocerybags:0'),
 C()],
 'How do you write your grocery list? Dinnerkind sorts it by aisle for you.',
 'Sort your grocery list like the store')

S(25,'Vegetarian week',[
 H('3 easy <em>vegetarian</em> dinners for busy weeknights','From the Dinnerkind app.','chickpea:4'),
 I(1,'Black Bean and Sweet Potato Tacos','45 minutes.','tacos:4'),
 I(2,'Crispy Chickpea Salad with Lemon-Tahini','30 minutes.','chickpea:0'),
 I(3,'Veggie Fried Rice with Egg','A good way to use up vegetables.','friedrice:2'),
 T('Shared groceries are <em>marked</em>','The list shows what\'s "Used in 2 dinners," so you buy it once and use it up.','redonion:3'),
 T('Pick <em>vegetarian</em> when you start','Dinnerkind plans the whole week around it.','sweetpotato:4'),
 C()],
 'Meatless Monday or every day? Dinnerkind has vegetarian weeks with one grocery list.',
 '3 easy vegetarian dinners for busy weeknights')

S(26,'Tired of chicken',[
 H('Tired of chicken? <em>5 dinners</em> that aren\'t chicken','','salmon:4'),
 I(1,'Honey Mustard Salmon with Green Beans','','salmon:9'),
 I(2,'Pork Chops with Apples and Onions','','porkchops:1'),
 I(3,'Beef and Broccoli Stir-Fry','','stirfry:2'),
 I(4,'Garlic Lemon Shrimp with Broccoli','','shrimp:9'),
 I(5,'Black Bean and Sweet Potato Tacos','','tacos:2'),
 C('<em>500 recipes</em> in Dinnerkind, with one grocery list each week.',screen='recipes.jpg')],
 'Which one are you making first? All 5 are in the Dinnerkind app.',
 'Tired of chicken? 5 dinners that aren\'t chicken')

S(27,'Signs you need a plan',[
 H('6 signs you need a <em>dinner plan</em>','No judgment. We\'ve done all 6.','fridge:7'),
 I(1,'You go to the store 3 times a week','','cart:2'),
 I(2,'There\'s always half an onion in the fridge','','onion:3'),
 I(3,'"What\'s for dinner?" starts at 5:30','','timer:4'),
 I(4,'You own 4 bottles of the same spice','','pantry:5'),
 I(5,'Takeout is the backup plan most nights','','takeout:2'),
 I(6,'You throw out herbs every week','','herbs:9'),
 C()],
 'How many did you get? Dinnerkind plans 7 dinners and one grocery list.',
 '6 signs you need a dinner plan')

S(28,'Swap a dinner',[
 H('Don\'t like one of this week\'s dinners? <em>Swap it.</em>','','tomatopasta:2'),
 P('Your week is planned','7 dinners from 2 questions.','this-week.jpg','pan:7'),
 T('One doesn\'t fit?','Too long for Tuesday, or the kids won\'t eat it.','plate:0'),
 P('Swap or skip it','Pick another dinner, or skip the night.','this-week-2.jpg','curry:3'),
 T('Thumbs down it','So it doesn\'t come back.','lasagna:5'),
 C()],
 'What\'s the dinner your family always vetoes? In Dinnerkind you can swap or skip any night.',
 'Don\'t like one of this week\'s dinners? Swap it.')

S(29,'Red onion zero waste',[
 H('Stop throwing out <em>half a red onion</em>','','redonion:0'),
 T('Dinner 1','Beef patties with a cucumber salad. Thin slices of onion in the salad.','beef:0'),
 T('Dinner 2','Chicken rice bowls a day later. The other half, chopped on top.','ricebowl:3'),
 T('Same week, one onion','Two dinners, two days apart, nothing left in the drawer.','redonion:6'),
 P('Planned <em>for you</em>','Dinnerkind shows what each dinner shares with an earlier one.','this-week-2.jpg','redonion:1'),
 C()],
 'Where does your other half of the onion go? Dinnerkind plans a dinner for it.',
 'Stop throwing out half a red onion')

S(30,'Rate your dinner chaos',[
 H('Rate your weeknight dinner chaos, <em>1 to 5</em>','','pan:1'),
 I(1,'"We have a plan and stick to it."','Teach us.','planner:5'),
 I(2,'"We have a plan. Sometimes."','','board:4'),
 I(3,'"We figure it out at 5."','','fridge:3'),
 I(4,'"We figure it out at 6:30."','','cerealmilk:7'),
 I(5,'"Dinner is whatever is in the car."','','takeout:6'),
 C('Get to a 1 with <em>7 dinners and one list</em>, planned in 2 questions.')],
 'What number are you this week? Comment below.',
 'Rate your weeknight dinner chaos, 1 to 5')
