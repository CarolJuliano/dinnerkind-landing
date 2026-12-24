from base import *
# 31-58

S(31,'The 10 minute Sunday',[
 H('The <em>10-minute Sunday</em> that fixes weeknight dinners','No cooking. Just deciding.','planner:5'),
 I(1,'Look at the week','Which nights are busy? Who\'s home?','planner:3'),
 I(2,'Open the fridge','What needs to be used first?','fridge:6'),
 I(3,'Pick the dinners','Quick ones on busy nights. Soft groceries first.','board:2'),
 I(4,'Make one list','Sorted by aisle, so the shop is fast.','grocerylist:4'),
 T('That\'s it','The rest of the week, dinner is already decided.','pan:6'),
 P('Or do it in <em>2 questions</em>','Dinnerkind plans 7 dinners and the list for you.','first-week.jpg','market:3'),
 C()],
 'What does your Sunday look like? Save this and try it this week.',
 'The 10-minute Sunday that fixes weeknight dinners')

S(32,'Feta two ways',[
 H('One block of feta. <em>Two dinners.</em>','No more dried-out feta in the back of the fridge.','feta:6'),
 T('Dinner 1','Crumble half over a big Greek-style salad.','feta:3'),
 T('Dinner 2','A day or two later, the rest goes on rice bowls or baked with tomatoes.','feta:9'),
 T('Keep it fresh','Store opened feta in its brine, or in salted water, in a sealed container.','feta:0'),
 P('This is how <em>Dinnerkind</em> plans','"From Sun: feta, dill, red onion." The app shows what carries over.','this-week-2.jpg','feta:6'),
 C()],
 'Feta fans, save this. Dinnerkind plans dinners that use the whole block.',
 'One block of feta, two dinners')

S(33,'Things parents say at 530',[
 H('Things every parent says at <em>5:30 PM</em>','','pan:1'),
 I(1,'"Dinner is in 10 minutes." (It is not.)','','timer:1'),
 I(2,'"We have food at home."','','fridge:2'),
 I(3,'"Just eat a snack."','','apples:1'),
 I(4,'"Who used the last of the milk?"','','cerealmilk:2'),
 I(5,'"Why is there no onion? I bought onions."','','onion:4'),
 T('Plan once, say these <em>less</em>','A week of dinners decided before Monday.','sheetpan:6'),
 C()],
 'Which one did you say today? Be honest.',
 'Things every parent says at 5:30 PM')

S(34,'POV you have a plan',[
 H('POV: it\'s Tuesday and dinner is <em>already planned</em>','','board:3'),
 T('5:00 PM','You already know what\'s for dinner.','plate:4'),
 T('5:05 PM','Everything is in the fridge. You bought it Sunday.','fridgeveg:2'),
 T('5:10 PM','The spinach from Sunday\'s salad goes in tonight.','spinach:3'),
 P('5:15 PM','You follow one step at a time.','cook-step1.jpg','pan:6'),
 T('5:45 PM','Dinner is on the table. Nothing went to waste.','frittata:0'),
 C()],
 'Want this Tuesday? Dinnerkind plans 7 dinners and one list.',
 'POV: it\'s Tuesday and dinner is already planned')

S(35,'Shopping with kids',[
 H('Grocery shopping <em>with kids</em>: 5 things that help','','cart:3'),
 I(1,'Go with a list','Fewer "can we get this?" detours.','grocerylist:3'),
 I(2,'Sort it by aisle','Less time in the store means fewer meltdowns.','storeproduce:3'),
 I(3,'Give them a job','"Find 4 apples." "Grab the eggs."','apples:7'),
 I(4,'Let them pick one dinner','They\'re more likely to eat it.','tacos:3'),
 I(5,'Eat first','Never shop with hungry kids. Or a hungry you.','apples:3'),
 C()],
 'What\'s your best tip for shopping with kids? Tell us below.',
 'Grocery shopping with kids: 5 things that help')

S(36,'One list vs 3 trips',[
 H('One list vs. <em>three trips</em> to the store','','grocerybags:4'),
 T('Without a plan','Sunday: big shop. Wednesday: "quick" trip. Friday: forgot the rice.','cart:2'),
 T('Every extra trip','More time, more gas, and more things you didn\'t need.','storeproduce:9'),
 T('With one list','Every ingredient for 7 dinners, bought in one shop.','grocerylist:4'),
 P('Merged and sorted','Dinnerkind puts the whole week on one list, sorted by aisle.','groceries.jpg','market:6'),
 C()],
 'How many times did you go to the store last week? Be honest.',
 'One list vs. three trips to the store')

S(37,'Why meal plans dont stick',[
 H('5 reasons your meal plans <em>don\'t stick</em>','','planner:7'),
 I(1,'It takes too long to make','An hour of planning every Sunday? No one keeps that up.','timer:4'),
 I(2,'The recipes are too ambitious','Keep busy nights simple.','pan:1'),
 I(3,'Groceries go bad before you cook them','Soft food needs to come early in the week.','fridgeveg:6'),
 I(4,'Nobody likes the dinners','Plan around foods your family won\'t eat.','plate:0'),
 I(5,'Life happens','Plans need a skip button.','takeout:6'),
 C('Dinnerkind plans in <em>2 questions</em>, and you can swap or skip any night.')],
 'Which one breaks your plan every time?',
 '5 reasons your meal plans don\'t stick')

S(38,'Family of five',[
 H('Planning dinner for a <em>family of 5</em>','Without buying the whole store.','table:6'),
 I(1,'Set servings to 5','Recipes and the grocery list match your family.','plate:4'),
 I(2,'Cook dinners that scale','Sheet pans, chili, stir-fries, tacos.','sheetpan:3'),
 I(3,'Share ingredients across nights','Bigger packs get used in two dinners, not one.','grocerybags:0'),
 I(4,'Mark foods to avoid','Plan around what your family won\'t eat.','tacos:0'),
 C('Dinnerkind plans for <em>1 to 24 people</em>.')],
 'Big family? Save this. Dinnerkind lets you set servings from 1 to 24.',
 'Planning dinner for a family of 5')

S(39,'Allergies',[
 H('Planning dinners around <em>food allergies</em>','','board:0'),
 T('Tell the app once','Choose your family\'s allergens when you start.','board:3'),
 T('It plans around them','Dinners are picked to leave those allergens out.','pan:7'),
 T('Foods you avoid, too','Not an allergy, just a no? Mark it as a food to avoid.','plate:2'),
 T('Always check labels','Packaged foods can change. Read the label every time.','pantry:6'),
 C()],
 'Planning around allergies? Dinnerkind lets you set allergens and foods to avoid. Always check labels.',
 'Planning dinners around food allergies')

S(40,'Sunday fridge clean out',[
 H('The <em>Sunday fridge clean-out</em> before you plan','5 minutes. Saves a lot of food.','fridge:5'),
 I(1,'Pull out anything open','Half a lemon, half an onion, the end of the spinach.','lemon:6'),
 I(2,'Check the drawers','Herbs and greens first.','fridgeveg:8'),
 I(3,'Toss what\'s gone','Be honest. Then let it go.','rotten:0'),
 I(4,'Plan the first dinner around what\'s left','Use it up on Monday or Tuesday.','frittata:9'),
 I(5,'Then make the list','Only buy what you don\'t already have.','grocerylist:2'),
 C()],
 'When did you last clean out your fridge? Save this for Sunday.',
 'The Sunday fridge clean-out before you plan')

S(41,'Cook mode',[
 H('Cooking with sauce on your hands? <em>One step at a time.</em>','','pan:7'),
 P('Big text, one step','No scrolling through a long recipe.','cook-step1.jpg','pan:4'),
 P('Ingredients right in the step','Highlighted, so you know what goes in now.','cook-step2.jpg','board:4'),
 T('Timers in the step','"Chicken: 6 min." Tap Start. The screen stays on while you cook.','timer:8'),
 C('Dinnerkind: 7 dinners, one list, and <em>one step at a time.</em>',screen='recipe.jpg')],
 'Do you read the whole recipe first, or wing it? Dinnerkind shows one step at a time.',
 'Cook dinner one step at a time')

S(42,'Every fridge on Thursday',[
 H('Every fridge on <em>Thursday</em>','','fridge:7'),
 I(1,'One lonely lemon half','','lemon:6'),
 I(2,'A bag of spinach you\'re afraid to open','','spinach:9'),
 I(3,'Herbs from Sunday','','cilantro:0'),
 I(4,'Three condiments and nothing to put them on','','fridge:4'),
 I(5,'An empty shelf where dinner should be','','emptyfridge:0'),
 T('Thursday doesn\'t have to look like this','Plan dinners that share groceries, so the week ends with a clean fridge.','frittata:1'),
 C()],
 'Is this your fridge right now? Tag someone whose fridge looks like this.',
 'Every fridge on Thursday')

S(43,'Five stages of whats for dinner',[
 H('The 5 stages of <em>"what\'s for dinner?"</em>','','plate:2'),
 I(1,'Denial','"It\'s only 4. I have time."','timer:1'),
 I(2,'Searching','Opening the fridge for the third time.','fridge:2'),
 I(3,'Bargaining','"What if we just have snacks?"','cerealmilk:3'),
 I(4,'Giving up','Opening the takeout app.','takeout:2'),
 I(5,'Acceptance','"Next week I\'m planning."','planner:2'),
 C('Skip all 5 stages: <em>7 dinners</em>, planned in 2 questions.')],
 'Which stage are you at right now?',
 'The 5 stages of "what\'s for dinner?"')

S(44,'You dont need 30 recipes',[
 H('Unpopular opinion: you don\'t need <em>30 new recipes</em>','','board:4'),
 T('You need about 7 a week','Dinners your family will actually eat.','plate:3'),
 T('That share groceries','So the cilantro and spinach get used up.','herbs:4'),
 T('That fit your nights','Quick on Tuesday. Something bigger on Sunday.','roastchicken:7'),
 T('And a few new ones','Mixed in, not a whole week of experiments.','curry:4'),
 T('Thumbs up the <em>winners</em>','So they come back. Thumbs down the flops.','tomatopasta:5'),
 C()],
 'Agree or disagree? Tell us in the comments.',
 'Unpopular opinion: you don\'t need 30 new recipes')

S(45,'If your list looks like this',[
 H('If your grocery list <em>looks like this</em>, read on','','grocerylist:3'),
 I(1,'"Stuff for dinner"','That\'s not an item.','cart:3'),
 I(2,'"Onion?"','Do you have one or not?','onion:5'),
 I(3,'Random order','Dairy, then produce, then back to dairy.','storeproduce:6'),
 I(4,'On three different phones','Nobody has the full list.','grocerylist:2'),
 P('Here\'s a <em>better list</em>','Every ingredient for 7 dinners, sorted by aisle, shared with your family.','groceries.jpg','market:1'),
 C()],
 'Show us your grocery list. Is it a mess too?',
 'If your grocery list looks like this, read on')

S(46,'Herbs last longer',[
 H('Fresh herbs going limp? <em>3 fixes</em>','','herbbunch:5'),
 I(1,'Store them like flowers','Trim the stems and stand them in a jar of water in the fridge.','cilantro:1'),
 I(2,'Wrap tender leaves','Dill and basil-type herbs: a damp paper towel in a bag.','herbbunch:1'),
 I(3,'Plan two dinners for one bunch','The real fix. Use the bunch while it\'s fresh.','cilantro:6'),
 C()],
 'Which herb do you throw out the most? Dinnerkind plans two dinners for one bunch.',
 'Fresh herbs going limp? 3 fixes')

S(47,'Without vs with a list',[
 H('Me at the store: <em>without</em> a list vs. <em>with</em> one','','cart:2'),
 T('Without','"What was I here for?"','storeproduce:9'),
 T('Without','Bought: snacks, cilantro, a third jar of mustard.','pantry:4'),
 T('Without','Forgot: the one thing dinner needed.','onion:1'),
 T('With','Every ingredient, sorted by aisle.','grocerylist:4'),
 T('With','In and out. Dinner for the week is covered.','grocerybags:0'),
 C()],
 'Be honest: are you a list person or a wing-it person?',
 'Me at the store: without a list vs. with one')

S(48,'Weeknight dinner rules',[
 H('6 weeknight dinner rules for <em>busy families</em>','','sheetpan:9'),
 I(1,'Decide before you\'re hungry','','planner:5'),
 I(2,'Short recipes on busy nights','','stirfry:8'),
 I(3,'Soft groceries first','','spinach:5'),
 I(4,'One pan when you can','','sheetpan:4'),
 I(5,'A night off is part of the plan','','pizza:0'),
 I(6,'Thumbs down what nobody liked','','lasagna:6'),
 C()],
 'Which rule does your family break the most?',
 '6 weeknight dinner rules for busy families')

S(49,'Pasta free week',[
 H('Not spaghetti <em>again.</em> 5 dinners to try instead','From the Dinnerkind app.','tomatopasta:7'),
 I(1,'Skillet Chicken Pot Pie with Biscuits','','potpie:1'),
 I(2,'Chicken Souvlaki Rice Bowls','','ricebowl:0'),
 I(3,'Veggie Fried Rice with Egg','','friedrice:3'),
 I(4,'Pork Chops with Apples and Onions','','porkchops:3'),
 I(5,'Greek Beef Patties with Cucumber Salad','','beef:0'),
 C('Get a week of dinners like these with <em>one grocery list.</em>',screen='recipes.jpg')],
 'Is spaghetti on repeat in your house? Which one are you trying first?',
 'Not spaghetti again: 5 dinners to try instead')

S(50,'From Sun explained',[
 H('What <em>"From Sun"</em> means in Dinnerkind','','board:3'),
 P('Your week is planned','Each dinner is picked to share groceries with another one.','this-week-2.jpg','pan:6'),
 T('"From Sun: feta, dill, red onion"','That dinner uses what you opened for Sunday\'s dinner.','redonion:1'),
 T('Within 2 days','So it\'s still fresh when you use it again.','herbs:5'),
 P('Shown on the list too','"Used in 2 dinners," so you know why it\'s there.','groceries-2.jpg','market:7'),
 C()],
 'Did you know dinners could share groceries like this?',
 'What "From Sun" means in Dinnerkind')

S(51,'Questions at dinner',[
 H('Questions only parents get <em>at dinner</em>','','table:6'),
 I(1,'"Is this the same as last time?"','','plate:3'),
 I(2,'"Why is it green?"','','broccoli:1'),
 I(3,'"Can I have cereal instead?"','','cerealmilk:7'),
 I(4,'"What\'s for dinner tomorrow?"','At least you can answer this one.','planner:3'),
 C('Know the answer to #4 <em>all week</em>: 7 dinners, planned.')],
 'What does your kid ask at dinner? Tell us below.',
 'Questions only parents get at dinner')

S(52,'One ingredient nobody eats',[
 H('Your family won\'t eat one ingredient? <em>Plan around it.</em>','','plate:0'),
 T('The problem','Great recipes, with one thing nobody will touch.','plate:2'),
 T('Mark it as a food to avoid','Tell Dinnerkind once when you set up.','board:2'),
 T('It plans around it','Your week is picked without it.','pan:6'),
 T('Still not a fit?','Swap that dinner for another one, or skip the night.','tacos:3'),
 C()],
 'What\'s the one ingredient your family won\'t touch?',
 'Your family won\'t eat one ingredient? Plan around it.')

S(53,'Sweet potato two ways',[
 H('One bag of sweet potatoes. <em>Two dinners.</em>','','sweetpotato:1'),
 T('Dinner 1','Black Bean and Sweet Potato Tacos.','tacos:4'),
 T('Dinner 2','A day or two later, the rest goes into a creamy soup.','sweetpotato:6'),
 T('Sweet potatoes keep well','Store them somewhere cool and dark, not in the fridge.','sweetpotato:7'),
 C()],
 'Sweet potato fan? Save this. Dinnerkind plans dinners that use the whole bag.',
 'One bag of sweet potatoes, two dinners')

S(54,'Dinner chaos vs plan',[
 H('Monday to Friday, <em>with</em> a dinner plan','','planner:2'),
 T('Monday','Salmon. The fish is fresh from Sunday\'s shop.','salmon:0'),
 T('Tuesday','Frittata with the rest of the spinach.','frittata:7'),
 T('Wednesday','Stir-fry. No "quick" trip to the store.','stirfry:3'),
 T('Thursday','Tacos with the rest of the cilantro.','tacos:0'),
 T('Friday','Night off. Nothing was bought for it.','pizza:6'),
 C()],
 'What does your Monday to Friday look like?',
 'Monday to Friday, with a dinner plan')

S(55,'5 features',[
 H('5 Dinnerkind features you might have <em>missed</em>','','pan:4'),
 I(1,'Servings from 1 to 24','Set it for your household.','plate:4'),
 I(2,'Skip a night','Eating out? Skip it.','takeout:6'),
 I(3,'Shop together','Share the list. It works between iPhone and Android.','grocerybags:4'),
 I(4,'Timers inside each step','And the screen stays on while you cook.','timer:8'),
 I(5,'Thumbs up, thumbs down','Tell it what your family liked.','lasagna:7'),
 C()],
 'Which one did you not know about?',
 '5 Dinnerkind features you might have missed')

S(56,'Plan around soft food',[
 H('Plan your week around <em>what spoils first</em>','','fridgeveg:0'),
 T('Days 1 to 2','Fish, fresh herbs, bagged greens.','salmon:6'),
 T('Days 3 to 4','Peppers, zucchini, broccoli, chicken from the freezer.','broccoli:2'),
 T('Days 5 to 7','Carrots, potatoes, cabbage, onions, canned beans, rice.','carrots:6'),
 T('Why it works','The food that turns first gets eaten first.','storeproduce:1'),
 C()],
 'Save this before you write your next grocery list.',
 'Plan your week around what spoils first')

S(57,'Hard to stop thinking about dinner',[
 H('3 questions to answer <em>before</em> the week starts','','planner:3'),
 I(1,'Which nights are busy?','Those get the quick dinners.','timer:1'),
 I(2,'What\'s already in the fridge?','Use it first.','fridge:6'),
 I(3,'What does everyone like?','Plan more of that. Less of the flops.','tacos:0'),
 T('Then stop thinking about it','Dinner is decided. Monday through Sunday.','sheetpan:6'),
 P('Dinnerkind asks you <em>2 questions</em>','Then plans 7 dinners and one grocery list.','first-week.jpg','market:3'),
 C()],
 'Which question is hardest for you to answer?',
 '3 questions to answer before the week starts')

S(58,'Signs youre the dinner person',[
 H('Signs you\'re the <em>dinner person</em> in your house','','pan:1'),
 I(1,'Everyone asks you what\'s for dinner','','plate:2'),
 I(2,'You know exactly what\'s in the fridge','','fridge:6'),
 I(3,'You\'re the only one who knows where the list is','','grocerylist:3'),
 I(4,'You start thinking about dinner at lunch','','timer:1'),
 T('Share the load','Plan the week once, and share the list with the whole family.','grocerybags:4'),
 C()],
 'Tag the dinner person in your house.',
 'Signs you\'re the dinner person in your house')
