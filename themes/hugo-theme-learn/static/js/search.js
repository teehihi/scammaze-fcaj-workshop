var lunrIndex, pagesIndex;
lunr.tokenizer.separator = /[^\p{L}\p{M}\p{N}]/u;

function endsWith(str, suffix) {
  return str.indexOf(suffix, str.length - suffix.length) !== -1;
}

// Initialize lunrjs using our generated index file
function initLunr() {
  if (!endsWith(baseurl, "/")) {
    baseurl = baseurl + "/";
  }

  // First retrieve the index file
  $.getJSON(baseurl + "index.json")
    .done(function (index) {
      pagesIndex = index;
      // Set up lunrjs by declaring the fields we use
      // Also provide their boost level for the ranking
      lunrIndex = lunr(function () {
        this.ref("uri");
        this.field("title", {
          boost: 15,
        });
        this.field("tags", {
          boost: 10,
        });
        this.field("content", {
          boost: 5,
        });

        this.pipeline.remove(lunr.stemmer);
        this.pipeline.remove(lunr.trimmer);
        this.searchPipeline.remove(lunr.stemmer);

        // Feed lunr with each file and let lunr actually index them
        pagesIndex.forEach(function (page) {
          this.add(page);
        }, this);
      });
    })
    .fail(function (jqxhr, textStatus, error) {
      var err = textStatus + ", " + error;
      console.error("Error getting Hugo index file:", err);
    });
}

/**
 * Trigger a search in lunr and transform the result
 *
 * @param  {String} query
 * @return {Array}  results
 */
function search(queryTerm) {
  var terms = queryTerm.toLowerCase().match(/[\p{L}\p{M}\p{N}]+/gu);
  if (!lunrIndex || !terms) return [];

  return lunrIndex.query(function (query) {
    terms.forEach(function (term) {
      query.term(term, { boost: 100 });
      query.term(term, { boost: 10, wildcard: lunr.Query.wildcard.TRAILING });
    });
  }).map(function (result) {
    return pagesIndex.find(function (page) {
      return page.uri === result.ref;
    });
  });
}

// Let's get started
initLunr();
$(document).ready(function () {
  var searchList = new autoComplete({
    /* selector for the search box element */
    selector: $("#search-by").get(0),
    /* source is the callback to perform the search */
    source: function (term, response) {
      response(search(term));
    },
    /* renderItem displays individual search results */
    renderItem: function (item, term) {
      var position = item.content.toLowerCase().indexOf(term.toLowerCase());
      var context = position < 0 ? "" : item.content.slice(
        Math.max(0, position - 36), position + term.length + 36,
      ).trim();

      return $("<div>").addClass("autocomplete-suggestion")
        .attr("data-uri", item.uri)
        .attr("data-term", term)
        .text("» " + item.title)
        .append($("<div>").addClass("context").text(context))
        .get(0).outerHTML;
    },
    /* onSelect callback fires when a search suggestion is chosen */
    onSelect: function (e, term, item) {
      location.href = item.getAttribute("data-uri");
    },
  });
});
