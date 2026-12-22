import { renderTooltip } from './renderers.js'

class Tooltip {
    constructor(container) {
        /*
            events bubble up through the parents hierarchy and will eventually end up here in container,
            so it makes life easier to register just 3 events total (i.e. applying event delegation)
            instead of 3 events on each element which can trigger a tooltip
        */
        this.container = container;

        this.container.addEventListener(
            'mouseover',
            this.handleMouseOver.bind(this)
        );

        this.container.addEventListener(
            'mouseout',
            this.handleMouseOut.bind(this)
        );

        this.container.addEventListener(
            'mousemove',
            this.handleMouseMove.bind(this)
        );

        this.tooltipElement = document.getElementById('item-tooltip');

        /*
            a reference to the empty tooltip HTML structure can only be obtained on init, i.e. here,
            and needs to be passed to the function
        */
        this.tooltipElementEmpty = this.tooltipElement.cloneNode(true);

        /* we want only one tooltip active at a time */
        this.activeTarget = null;

        /* storing the latest animation frame request */
        this.animationFrame = null;
    }

    handleMouseOver(event) {
        /*
            .closest() goes up the hierarchy until it reaches a matching element;
            useful when there are multiple child elements
        */
        const target = event.target.closest('[data-has-tooltip]');

        /* if no valid trigger was found */
        if (!target || !this.container.contains(target)) return;

        /* to prevent children of the same trigger from triggering multiple times */
        if (this.activeTarget === target) return;

        this.activeTarget = target;

        renderTooltip({
            ttElement: this.tooltipElement,
            ttSkeleton: this.tooltipElementEmpty,
            itemdata: JSON.parse(target.dataset.itemInfo)
        });

        this.tooltipElement.hidden = false;
    }

    handleMouseOut(event) {
        const target = event.target.closest('[data-has-tooltip]');

        if (!target || !this.container.contains(target)) return;

        /* do not hide when moving between children of the same triggering element  */
        if (target.contains(event.relatedTarget)) return;

        this.activeTarget = null;
        this.tooltipElement.hidden = true;
    }

    handleMouseMove(event) {
        const target = event.target.closest('[data-has-tooltip]');

        if (!target || !this.container.contains(target)) return;

        // Schedule at most one position update per animation frame.
        if (this.animationFrame) return;

        this.animationFrame = requestAnimationFrame(() => {
            this.update_position(event);
            this.animationFrame = null;
        });
    }

    update_position(e) {
        const tt = this.tooltipElement;

        const offset = 12;
        const tooltipWidth = tt.offsetWidth;
        const tooltipHeight = tt.offsetHeight;

        let x = e.clientX + offset;
        let y = e.clientY + offset;

        if (x + tooltipWidth > window.innerWidth) {
            x = e.clientX - tooltipWidth - offset;
        }

        if (y + tooltipHeight > window.innerHeight) {
            y = e.clientY - tooltipHeight - offset;
        }

        /* make sure it does not go outside the screen boundaries */
        x = Math.max(0, x);
        y = Math.max(0, y);

        tt.style.left = x + "px";
        tt.style.top = y + "px";
    }
}

const tooltip = new Tooltip(document.getElementById('app'));