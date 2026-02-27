$(document).ready(function () {

  var $main = $('#sliderMain');
  var $nav  = $('#sliderNav');

  if ($main.length && $nav.length && $main.find('.slide-item').length > 0) {

  var depth = 0;

  $main.slick({
    slidesToShow:   1,
    slidesToScroll: 1,
    arrows:         false,
    fade:           true,
    speed:          350,
    infinite:       true,
  });

  $nav.slick({
    slidesToShow:   5,
    slidesToScroll: 1,
    arrows:         false,
    dots:           false,
    infinite:       true,
    centerMode:     true,
    centerPadding:  '0px',
    focusOnSelect:  true,
    responsive: [
      {
        breakpoint: 641,
        settings: {
          slidesToShow:  3,
          centerMode:    true,
          centerPadding: '12.5%',
          swipe:         true,
          touchMove:     true,
        },
      },
    ],
  });

  $nav.on('beforeChange', function (e, slick, oldIdx, newIdx) {
    if (depth > 0) return;
    depth++;
    $main.slick('slickGoTo', newIdx);
    depth--;
  });

  $main.on('beforeChange', function (e, slick, oldIdx, newIdx) {
    if (depth > 0) return;
    depth++;
    $nav.slick('slickGoTo', newIdx);
    depth--;
  });

  $('#btnPrev').on('click', function () { $nav.slick('slickPrev'); });
  $('#btnNext').on('click', function () { $nav.slick('slickNext'); });

  }

  if (typeof GLightbox !== 'undefined') {
    GLightbox({ selector: '.glightbox', touchNavigation: true, loop: true });
  }

  $(document).on('click', 'a[href^="#"]', function (e) {
    var id = this.getAttribute('href');
    if (id === '#') return;
    var $t = $(id);
    if ($t.length) {
      e.preventDefault();
      $('html, body').animate({ scrollTop: $t.offset().top - 80 }, 500);
      var collapseEl = document.getElementById('headerNav');
      if (collapseEl) {
        var bsCollapse = bootstrap.Collapse.getInstance(collapseEl);
        if (bsCollapse) bsCollapse.hide();
      }
    }
  });

});
