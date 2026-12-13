import json
FACETS=["Book","Shelf","Reading","Asking","Memory","Magic"]
V=[
 {"id":"lang","label":"Other languages","short":"Languages","words":[
  ["Shiori","Japanese 栞","A bookmark; first a bent branch marking the way home.","Book"],
  ["Grantha","Sanskrit","A book; literally a knot, for palm leaves tied with string.","Book"],
  ["Leabhar","Irish","Book.","Book"],
  ["Tsundoku","Japanese 積ん読","Books bought and left in a pile, unread.","Shelf"],
  ["Bunko","Japanese 文庫","A book collection; also the small paperback.","Shelf"],
  ["Maktaba","Arabic, Swahili","Library: the place of writing.","Shelf"],
  ["Polka","Russian, Polish","Shelf.","Shelf"],
  ["Estante","Spanish","Bookshelf; from estar, to stand.","Shelf"],
  ["Dokusho","Japanese 読書","Reading, as a pastime.","Reading"],
  ["Lesen","German","To read; also to gather, as in the grape harvest.","Reading"],
  ["Leeslamp","Dutch","Reading lamp.","Reading"],
  ["Saudade","Portuguese","Longing for something absent.","Memory"],
  ["Hiraeth","Welsh","Longing for a home you cannot return to.","Memory"],
  ["Kotodama","Japanese 言霊","The spirit believed to live in words.","Magic"]]},
 {"id":"names","label":"Hidden names","short":"Names","words":[
  ["Acetate","Ace + Tate","The eyewear material, split into two people.","Book",["Ace","Tate"]],
  ["Philosophy","Phil + Sophy","Love of wisdom, hiding Phil and Sophy.","Asking",["Phil","o","Sophy"]],
  ["Marginalia","Gina + Lia","Notes in the margin, hiding Gina and Lia.","Reading",["Mar","Gina","Lia"]],
  ["Lexicon","Lexi + Con","A word-book, hiding Lexi and Con.","Book",["Lexi","Con"]],
  ["Shelfmark","Shelf + Mark","Where a book stands in a library.","Shelf",["Shelf","Mark"]],
  ["Bookmark","Book + Mark","Where you stopped.","Book",["Book","Mark"]],
  ["Novella","Nov + Ella","A short novel, hiding Ella.","Reading",["Nov","Ella"]],
  ["Annals","Ann + Al","A year-by-year record, hiding Ann and Al.","Memory",["Ann","Al","s"]],
  ["Stanza","Stan + za","A room of a poem, hiding Stan.","Reading",["Stan","za"]]]},
 {"id":"folk","label":"Folklore","short":"Folklore","words":[
  ["Tsukumogami","Japan","Objects that gain a spirit after a hundred years. Old books too.","Magic"],
  ["Muninn","Norse","Odin’s raven of memory, who flies out each day and reports back.","Memory"],
  ["Mimir","Norse","The head Odin keeps and consults for wisdom.","Asking"],
  ["Brazen Head","Medieval Europe","A brass head said to answer any question.","Asking"],
  ["Sortes","Rome and after","Ask a question, open a book at random, read the answer.","Asking"],
  ["Sibyl","Greece and Rome","A prophetess; the Sibylline Books were sold to a Roman king.","Book"],
  ["Brownie","Scotland","A household spirit who works at night while you sleep.","Shelf"],
  ["Kobold","Germany","A house spirit; cobalt is named after it.","Shelf"],
  ["Domovoi","Slavic","The spirit of the house, kept behind the stove.","Shelf"],
  ["Will-o’-the-wisp","Britain","A light over the marsh that leads travellers on.","Magic"]]},
 {"id":"classic","label":"Greek, Roman, Latin","short":"Classical","words":[
  ["Mnemosyne","Greek","Memory, mother of the nine Muses.","Memory"],
  ["Clio","Greek","Muse of history; from kleos, fame.","Book"],
  ["Calliope","Greek","Muse of epic: beautiful voice.","Reading"],
  ["Hermes","Greek","Messenger; the root of hermeneutics, interpretation.","Asking"],
  ["Minerva","Roman","Wisdom, and her owl.","Asking"],
  ["Penates","Roman","Gods of the store-cupboard, the penus.","Shelf"],
  ["Lares","Roman","Household gods, kept in a little shrine.","Shelf"],
  ["Janus","Roman","God of doors; looks back and forward.","Memory"],
  ["Lumen","Latin","Light.","Magic"],
  ["Liber","Latin","Book; first the inner bark of a tree.","Book"],
  ["Codex","Latin","A bound book; first a block of wood.","Book"],
  ["Lectio","Latin","Reading, as in lectio divina.","Reading"]]},
 {"id":"lit","label":"Phrases from literature","short":"Literature","words":[
  ["Dukedom Large Enough","The Tempest","“My library / Was dukedom large enough.”","Shelf"],
  ["No Frigate","Emily Dickinson","“There is no Frigate like a Book.”","Book"],
  ["A Kind of Library","Borges","Paradise imagined as a kind of library.","Shelf"],
  ["Babel","Borges","The Library of Babel holds every possible book.","Shelf"],
  ["Books Do Furnish a Room","Anthony Powell","A 1971 novel title, now a saying.","Shelf"],
  ["Pale Fire","Nabokov, from Timon of Athens","The moon’s light, stolen from the sun.","Magic"],
  ["Such Stuff","The Tempest","“We are such stuff / As dreams are made on.”","Magic"],
  ["Drown My Book","The Tempest","Prospero gives up his magic with his book.","Magic"],
  ["Madeleine","Proust","The cake that brings back a whole past.","Memory"],
  ["Pleasure-Dome","Coleridge, Kubla Khan","The stately dome decreed in Xanadu.","Magic"]]}]
out=[]
for v in V:
  ws=[]
  for w in v["words"]:
    d={"w":w[0],"src":w[1],"gloss":w[2],"facet":w[3]}
    if len(w)>4: d["parts"]=w[4]
    ws.append(d)
  out.append({"id":v["id"],"label":v["label"],"short":v["short"],"words":ws})
DATA=json.dumps({"facets":FACETS,"views":out},ensure_ascii=False)
