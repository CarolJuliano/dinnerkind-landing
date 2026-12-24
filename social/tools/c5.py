from base import *
# 77-93

S(77,'Celery two ways',[
 H('One bunch of celery. <em>Two dinners.</em>','Not one recipe and a sad drawer.','celery:6'),
 T('Dinner 1','Chopped into a soup with carrots and onion.','soup:9'),
 T('Dinner 2','Sliced thin into a stir-fry.','stirfry:8'),
 T('Keep it crisp','Wrap it in foil and keep it in the fridge drawer.','celery:1'),
 P('Planned for you','Dinnerkind plans dinners that share groceries within 2 days.','this-week-2.jpg','celery:7'),
 C()],
 'How much of your last bunch of celery got used? Be honest.',
 'One bunch of celery, two dinners')

S(78,'Better the next day',[
 H('4 dinners that taste <em>better the next day</em>','','chili:9'),
 I(1,'Chili','The flavors have time to come together.','chili:9'),
 I(2,'Curry','Reheat it gently with a splash of water.','curry:0'),
 I(3,'Lasagna','It slices cleaner once it sets.','lasagna:7'),
 I(4,'Soup','Make a big pot. Lunch is done too.','soup:8'),
 T('Plan the leftovers','Cook once. Eat twice. Skip a night of cooking.','curry:9'),
 C()],
 'Which leftover is the best one? Tell us below.',
 '4 dinners that taste better the next day')

S(79,'Sheet pan formula',[
 H('The <em>sheet pan dinner</em> formula','One pan. Almost no dishes.','sheetpan:9'),
 I(1,'Pick a protein','Chicken thighs, sausage, salmon or chickpeas.','roastchicken:2'),
 I(2,'Add 2 vegetables','Broccoli, peppers, potatoes, carrots.','sheetpan:5'),
 I(3,'Oil, salt, one spice','Toss it all right on the pan.','sheetpan:4'),
 I(4,'Into a hot oven','Spread it out so it roasts, not steams.','sheetpan:8'),
 T('Dinner is ready','And there\'s one pan to wash.','sheetpan:6'),
 C()],
 'What goes on your sheet pan? Save this for a busy night.',
 'The sheet pan dinner formula')

S(80,'Home late',[
 H('Home late? <em>4 dinners</em> that still happen','','pan:7'),
 I(1,'Eggs and toast','Fried, scrambled, or a quick omelet.','eggs:5'),
 I(2,'Fried rice','Day-old rice works best.','friedrice:2'),
 I(3,'Pasta with what you have','Garlic, oil and a can of tomatoes.','tomatopasta:2'),
 I(4,'Quesadillas','Tortillas, cheese and leftover chicken.','tortillas:0'),
 T('Plan for late nights','Put the quick dinners on the busy days.','planner:3'),
 C()],
 'What\'s your go-to on a late night?',
 'Home late? 4 dinners that still happen')

S(81,'I will remember',[
 H('"I\'ll remember it. <em>I don\'t need a list.</em>"','','cart:2'),
 T('At the store','Got the chicken. Got the rice.','storeproduce:3'),
 T('At home','Forgot the onion. Forgot the garlic.','redonion:1'),
 T('Back at the store','"Just one thing." Leaves with 9 things.','grocerybags:4'),
 T('Write it once','One list with every ingredient for the week.','grocerylist:4'),
 P('Or skip the writing','Dinnerkind makes the list from your week\'s dinners.','groceries.jpg','market:6'),
 C()],
 'What do you always forget at the store?',
 'I\'ll remember it. I don\'t need a list.')

S(82,'Tortillas two ways',[
 H('One pack of tortillas. <em>Two dinners.</em>','','tortillas:5'),
 T('Dinner 1','Taco night.','tortillas:2'),
 T('Dinner 2','Quesadillas or wraps a day or two later.','tortillas:6'),
 T('Store them right','Keep the bag sealed. Opened packs keep longer in the fridge.','tortillas:8'),
 P('Planned for you','Dinnerkind plans dinners that share groceries within 2 days.','this-week-2.jpg','tacos:4'),
 C()],
 'Tacos or quesadillas? Pick one.',
 'One pack of tortillas, two dinners')

S(83,'Rice once',[
 H('Cook rice once. <em>Get two dinners.</em>','','rice:9'),
 T('Dinner 1','Rice bowls or a side for curry.','curry:4'),
 T('Dinner 2','Fried rice the next day.','friedrice:8'),
 T('Why it works','Cold, day-old rice fries up better than fresh.','friedrice:9'),
 T('Store it right','Cool it quickly, refrigerate it, and use it within a day or two.','rice:1'),
 C()],
 'Fried rice fans, where are you?',
 'Cook rice once, get two dinners')

S(84,'Freezer friendly',[
 H('5 dinners that <em>freeze well</em>','Make a double batch on a slow night.','soup:9'),
 I(1,'Chili','','chili:9'),
 I(2,'Soup','Not the creamy ones.','soup:8'),
 I(3,'Lasagna','Freeze it in portions.','lasagna:0'),
 I(4,'Curry','Freeze the rice separately.','curry:6'),
 I(5,'Shredded chicken','Cook it, shred it, freeze it flat in bags.','roastchicken:9'),
 C()],
 'What\'s in your freezer right now?',
 '5 dinners that freeze well')

S(85,'One pan nights',[
 H('Why <em>one-pan dinners</em> win on weeknights','','pan:6'),
 I(1,'Less to wash','One pan, one spoon.','pan:1'),
 I(2,'Fewer steps','Everything cooks together.','stirfry:2'),
 I(3,'Easy to plan','Protein, vegetable, sauce.','shrimp:3'),
 I(4,'Done fast','Most are ready in about 30 minutes.','pan:4'),
 C()],
 'What\'s your favorite one-pan dinner? Tell us below.',
 'Why one-pan dinners win on weeknights')

S(86,'Green beans two ways',[
 H('One bag of green beans. <em>Two dinners.</em>','','greenbeans:0'),
 T('Dinner 1','Next to salmon or chicken.','salmon:3'),
 T('Dinner 2','Tossed into a stir-fry later in the week.','greenbeans:9'),
 T('Keep them fresh','Store them dry in a bag in the fridge. Wash them right before cooking.','greenbeans:4'),
 P('Planned for you','Dinnerkind plans dinners that share groceries within 2 days.','this-week.jpg','greenbeans:7'),
 C()],
 'Green beans: yes or no in your house?',
 'One bag of green beans, two dinners')

S(87,'Good enough',[
 H('What a <em>good enough</em> dinner looks like','','eggs:5'),
 T('Not this','A 12-step recipe on a Tuesday.','board:4'),
 T('This','Eggs, toast and a salad.','eggs:5'),
 T('Or this','Pasta with garlic and a can of tomatoes.','tomatopasta:2'),
 T('Or this','Tacos from what\'s in the fridge.','tacos:0'),
 T('Good enough counts','A plan with easy nights is a plan you\'ll keep.','planner:5'),
 C()],
 'What\'s your "good enough" dinner?',
 'What a good enough dinner looks like')

S(88,'Salmon night',[
 H('Salmon night in <em>3 easy steps</em>','','salmon:9'),
 I(1,'Season it','Salt, pepper, lemon.','salmon:3'),
 I(2,'Roast it','Oven or a hot pan.','salmon:0'),
 I(3,'Add a side','Green beans, rice or a salad.','salmon:6'),
 T('Buy it close to dinner','Fresh fish is best cooked within a day or two.','salmon:5'),
 C()],
 'Salmon: love it or skip it?',
 'Salmon night in 3 easy steps')

S(89,'Shrimp fast',[
 H('The <em>fastest</em> dinner protein','','shrimp:9'),
 T('Shrimp','Cooks in a few minutes.','shrimp:6'),
 T('Stir-fry','With whatever vegetables need using.','shrimp:1'),
 T('Pasta','Toss it with pasta and a quick sauce.','pastabox:9'),
 T('Tacos','Taco night, faster.','tortillas:2'),
 T('Done when pink','Pull it off the heat as soon as it turns pink.','shrimp:7'),
 C()],
 'Shrimp tacos or shrimp pasta?',
 'The fastest dinner protein')

S(90,'Do not need',[
 H('Things you <em>don\'t need</em> to plan dinner','','planner:7'),
 I(1,'A 3-hour Sunday prep','','board:3'),
 I(2,'A spreadsheet','','grocerylist:3'),
 I(3,'20 matching containers','','mealprep:2'),
 I(4,'Fancy recipes','Simple dinners work.','sheetpan:6'),
 T('What you need','7 dinners and one grocery list.','grocerybags:0'),
 C()],
 'What did you think you needed? Tell us below.',
 'Things you don\'t need to plan dinner')

S(91,'Kids help',[
 H('4 dinner jobs <em>kids can do</em>','','table:7'),
 I(1,'Wash the vegetables','','carrots:0'),
 I(2,'Tear the lettuce','','wilted:7'),
 I(3,'Crack the eggs','','eggs:2'),
 I(4,'Set the table','','plate:4'),
 T('Fewer jobs for you','And kids who eat what they helped make.','frittata:0'),
 C()],
 'What job do your kids like best?',
 '4 dinner jobs kids can do')

S(92,'Apples for dinner',[
 H('Apples aren\'t just <em>snacks</em>','','apples:3'),
 T('Pork chops with apples','Apples and onions in the same pan.','porkchops:7'),
 T('Roasted with vegetables','Sweet and savory on one sheet pan.','sheetpan:5'),
 T('In a salad','Sliced thin with greens.','apples:1'),
 T('Store them cold','Apples last longer in the fridge than on the counter.','apples:5'),
 C()],
 'Would you try apples at dinner?',
 'Apples aren\'t just snacks')

S(93,'Taco night 3 ways',[
 H('Taco night, <em>3 ways</em>','','tacos:4'),
 I(1,'Beef','The classic.','tacos:0'),
 I(2,'Chicken','Use the rest in a rice bowl later in the week.','tacos:2'),
 I(3,'Black beans','No meat needed.','blackbeans:4'),
 T('Plan the toppings','Cilantro, onion and lime can go into two more dinners.','cilantro:1'),
 C()],
 'Beef, chicken or black bean?',
 'Taco night, 3 ways')
