jQuery(document).ready(function() {
    const cssTitle = [
        "font-weight: bold",
        "font-size: 32px",
        "color: #4d4d4d"
    ];
    const cssSubtitle = [
        "font-size: 16px",
        "color: #8d8d8d"
    ];
    const cssLink = [
        "color: #4078c0"
    ];
    console.log("%cJoão Magalhães\n%cSoftware Engineer 👨‍💻", cssTitle.join(";"), cssSubtitle.join(";"));
    console.log(
        "If you reach this area you're probably interested in getting to know me, let's have a chat at %cjoao@joao.me.",
        cssLink.join(";")
    );

    const menu = jQuery(".menu");
    const handle = jQuery(".menu > h3");
    handle.click(function() {
        menu.toggleClass("collapsed");
    });

    const headings = jQuery(".blog").find("h2[id], h3[id], h4[id], h5[id], h6[id]");
    headings.not(":has(a)").each(function() {
        const link = jQuery("<a class=\"heading\"></a>").attr("href", "#" + this.id);
        jQuery(this).wrapInner(link);
    });

    // the page is hidden until it is loaded, so the browser is not able to
    // scroll to the section of the address by itself, this waits for the page
    // to show and scrolls again once its fonts are in, as they move the section
    const section = document.getElementById(location.hash.slice(1));
    const navigation = performance.getEntriesByType("navigation")[0];
    if (section && navigation && navigation.type === "navigate") {
        let moved = false;
        jQuery(window).one("wheel touchstart mousedown keydown", function() {
            moved = true;
        });
        const show = function() {
            if (!moved) section.scrollIntoView();
        };
        const wait = function() {
            if (!section.getClientRects().length) return requestAnimationFrame(wait);
            show();
            document.fonts.ready.then(show);
        };
        wait();
    }
});
