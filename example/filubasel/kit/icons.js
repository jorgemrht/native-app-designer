/* native-app-designer kit · icons. The skill's own drawings, in the spirit of each platform's symbols: no SF Symbol and no
   Material Symbol file is in a page. Each icon names the symbol to build with: <i data-icon="trash"></i> becomes an inline
   drawing that carries data-symbol-ios (the SF Symbol's name) and data-symbol-android (the Material Symbol's name).
   An icon the set lacks is drawn as a labelled square: put its drawing in the page, an inline svg.pd-icon on a 24 grid with
   data-symbol-ios and data-symbol-android, never an image of a platform's symbol. */
(function () {
  'use strict';
  /* name: [SF Symbol, Material Symbol, path(s) on a 24 grid, optional Android path when the platform draws it differently] */
  var ICONS = {
    back: ['chevron.backward', 'arrow_back', 'M15 5l-7 7 7 7', 'M20 12H5m6-6l-6 6 6 6'],
    'chevron-left': ['chevron.backward', 'chevron_left', 'M15 5l-7 7 7 7'],
    'arrow-back': ['chevron.backward', 'arrow_back', 'M15 5l-7 7 7 7', 'M20 12H5m6-6l-6 6 6 6'],
    forward: ['chevron.forward', 'chevron_right', 'M9 5l7 7-7 7'],
    'chevron-right': ['chevron.forward', 'chevron_right', 'M9 5l7 7-7 7'],
    down: ['chevron.down', 'expand_more', 'M5 9l7 7 7-7'],
    up: ['chevron.up', 'expand_less', 'M5 15l7-7 7 7'],
    close: ['xmark', 'close', 'M6 6l12 12M18 6L6 18'],
    home: ['house', 'home', 'M4 11l8-7 8 7v9h-5v-6H9v6H4v-9z'],
    search: ['magnifyingglass', 'search', 'M10.5 17a6.5 6.5 0 1 1 0-13 6.5 6.5 0 0 1 0 13zm4.6-1.9L20 20'],
    more: ['ellipsis', 'more_vert', 'M6 12h.01M12 12h.01M18 12h.01', 'M12 6h.01M12 12h.01M12 18h.01'],
    menu: ['line.3.horizontal', 'menu', 'M4 7h16M4 12h16M4 17h16'],
    filter: ['line.3.horizontal.decrease', 'filter_list', 'M4 7h16M7 12h10M10 17h4'],
    sort: ['arrow.up.arrow.down', 'swap_vert', 'M8 5v14m0 0l-3-3m3 3l3-3M16 19V5m0 0l-3 3m3-3l3 3'],
    settings: ['gearshape', 'settings', 'M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm7.4-1.8a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V19a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H5a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3h.1a1.6 1.6 0 0 0 1-1.5V5a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8v.1a1.6 1.6 0 0 0 1.5 1H19a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z'],
    sliders: ['slider.horizontal.3', 'tune', 'M4 7h9m4 0h3M4 12h3m4 0h9M4 17h11m4 0h1M15 5v4M9 10v4M17 15v4'],
    sidebar: ['sidebar.leading', 'side_navigation', 'M4 5h16v14H4zM9.5 5v14M6.5 8.5h.5M6.5 11h.5'],
    inspector: ['sidebar.trailing', 'right_panel_open', 'M4 5h16v14H4zM14.5 5v14M17 8.5h.5M17 11h.5'],
    list: ['list.bullet', 'list', 'M9 7h11M9 12h11M9 17h11M4.5 7h.01M4.5 12h.01M4.5 17h.01'],
    grid: ['square.grid.2x2', 'grid_view', 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z'],

    add: ['plus', 'add', 'M12 5v14M5 12h14'],
    'plus-circle': ['plus.circle', 'add_circle', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm0-11v6m-3-3h6'],
    remove: ['minus', 'remove', 'M5 12h14'],
    check: ['checkmark', 'check', 'M5 12.5l4.5 4.5L19 7.5'],
    'check-circle': ['checkmark.circle', 'check_circle', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm-3.5-8l2.5 2.5 4.5-5'],
    'x-circle': ['xmark.circle', 'cancel', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm-3-11l6 6m0-6l-6 6'],
    edit: ['pencil', 'edit', 'M5 19l1-4L16.5 4.5l3 3L9 18l-4 1zM14.5 6.5l3 3'],
    compose: ['square.and.pencil', 'edit_square', 'M12 5H5v14h14v-7M10 14l1-3.5 7.5-7.5 2.5 2.5-7.5 7.5L10 14z'],
    duplicate: ['plus.square.on.square', 'library_add', 'M8 8h12v12H8zM16 8V4H4v12h4M14 11v6M11 14h6'],
    paste: ['document.on.clipboard', 'content_paste', 'M9 5H6v15h12V5h-3M9 3.5h6v3H9zM9 11h6M9 15h4'],
    cut: ['scissors', 'content_cut', 'M6.5 20a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zm11 0a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM8 15.5L16.5 4M16 15.5L7.5 4'],
    print: ['printer', 'print', 'M7 9V4h10v5M7 17H4V9h16v8h-3M7 14h10v6H7z'],
    'find-in-page': ['text.page.badge.magnifyingglass', 'find_in_page', 'M11 20H6V4h12v7M9 8h6M9 11h3M16 18.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zm1.8-.7L20 20'],
    like: ['hand.thumbsup', 'thumb_up', 'M8 11l4-7c1.5 0 2.3 1 2 2.6L13.500 10H19a1.500 1.500 0 0 1 1.500 1.800l-1.300 6A2 2 0 0 1 17.200 19.500H8zM8 11H4v8.500h4'],
    dislike: ['hand.thumbsdown', 'thumb_down', 'M16 13l-4 7c-1.500 0-2.300-1-2-2.600L10.500 14H5a1.500 1.500 0 0 1-1.500-1.800l1.300-6A2 2 0 0 1 6.800 4.500H16zM16 13h4V4.500h-4'],
    bold: ['bold', 'format_bold', 'M7 5h6a3.500 3.500 0 0 1 0 7H7zM7 12h7a3.500 3.500 0 0 1 0 7H7z'],
    trash: ['trash', 'delete', 'M5 7h14M10 7V5h4v2m-7 0l1 12h8l1-12M10 11v5m4-5v5'],
    archive: ['archivebox', 'archive', 'M4 5h16v4H4zM5 9v10h14V9M10 13h4'],
    share: ['square.and.arrow.up', 'share', 'M12 15V4m0 0L8 8m4-4l4 4M6 11H5v9h14v-9h-1', 'M17 8a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM7 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4zm10 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM8.8 11l6.4-3.6M8.8 13l6.4 3.6'],
    download: ['arrow.down.circle', 'download', 'M12 4v11m0 0l-4-4m4 4l4-4M5 19h14'],
    upload: ['arrow.up.circle', 'upload', 'M12 15V4m0 0L8 8m4-4l4 4M5 19h14'],
    copy: ['document.on.document', 'content_copy', 'M10 8h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2zM6 16H5a1.5 1.5 0 0 1-1.5-1.5V5.5A1.5 1.5 0 0 1 5 4h8.5A1.5 1.5 0 0 1 15 5.5V6'],
    paperclip: ['paperclip', 'attach_file', 'M16.5 7.5l-7.8 7.8a2.5 2.5 0 0 1-3.5-3.5l8.5-8.5a4 4 0 0 1 5.6 5.6l-8.5 8.5a5.5 5.5 0 0 1-7.8-7.8l7.8-7.8'],
    link: ['link', 'link', 'M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1'],
    refresh: ['arrow.clockwise', 'refresh', 'M19 12a7 7 0 1 1-2.1-5M19 4v4h-4'],
    undo: ['arrow.uturn.backward', 'undo', 'M9 8L5 12l4 4M5 12h9a5 5 0 0 1 0 10h-2'],
    redo: ['arrow.uturn.forward', 'redo', 'M15 8l4 4-4 4M19 12h-9a5 5 0 0 0 0 10h2'],
    heart: ['heart', 'favorite', 'M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.3 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z'],
    star: ['star', 'star', 'M12 4l2.5 5.2 5.5.8-4 4 1 5.6-5-2.8-5 2.8 1-5.6-4-4 5.5-.8L12 4z'],
    bookmark: ['bookmark', 'bookmark', 'M7 4h10v16l-5-3.5L7 20V4z'],
    flag: ['flag', 'flag', 'M6 4v16M6 5h11l-2 4 2 4H6'],

    person: ['person', 'person', 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm-7 8c.8-3.3 3.6-5 7-5s6.2 1.7 7 5'],
    account: ['person.crop.circle', 'account_circle', 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17zM12 13a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-5.500 5c1-2.300 3-3.500 5.500-3.500s4.500 1.200 5.500 3.500'],
    people: ['person.2', 'group', 'M9 12a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zm-6 7c.6-2.8 3-4.3 6-4.3s5.4 1.5 6 4.3M16 5.3a3.5 3.5 0 0 1 0 6.4m2 3.6c1.6.6 2.7 1.8 3 3.7'],
    logout: ['rectangle.portrait.and.arrow.right', 'logout', 'M10 4H5v16h5M15 8l4 4-4 4M19 12H9'],
    lock: ['lock', 'lock', 'M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3'],
    key: ['key', 'key', 'M8 15a4 4 0 1 1 2.8-6.8L20 8v4h-2v2h-2v2h-3.2A4 4 0 0 1 8 15zm-.5-3h.01'],
    shield: ['checkmark.shield', 'verified_user', 'M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3zm-2.8 9l2 2 3.8-4'],
    faceid: ['faceid', 'face', 'M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2M9 10v1.5M15 10v1.5M12 10v3h-1M9 15c.9.9 2 1.3 3 1.3s2.1-.4 3-1.3'],
    fingerprint: ['touchid', 'fingerprint', 'M12 11a1.5 1.5 0 0 1 1.5 1.5c0 2.5-.5 4.5-1.5 6.5M8.5 11.5a3.5 3.5 0 0 1 7 0c0 2.8-.6 5-1.8 7M6 12a6 6 0 0 1 12 0c0 2-.3 3.8-.9 5.5M5 8.5a8.5 8.5 0 0 1 14 0'],
    passkey: ['person.badge.key', 'passkey', 'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zm-5 8c.6-2.8 2.6-4.3 5-4.3 1.2 0 2.3.3 3.2.9M17 13a2.2 2.2 0 1 0 0-4.4 2.2 2.2 0 0 0 0 4.4zm0 0v6m0-2.5h2'],
    eye: ['eye', 'visibility', 'M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12zm9.5 3a3 3 0 1 0 0-6 3 3 0 0 0 0 6z'],
    'eye-off': ['eye.slash', 'visibility_off', 'M3 3l18 18M10.5 6A9.8 9.8 0 0 1 12 5.5c6 0 9.5 6.5 9.5 6.5a16 16 0 0 1-3.2 4M6.6 6.6A15.8 15.8 0 0 0 2.5 12S6 18.5 12 18.5c1.5 0 2.8-.4 4-1'],
    info: ['info.circle', 'info', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm0-9v5m0-8h.01'],
    warning: ['exclamationmark.triangle', 'warning', 'M10.3 4.8L2.9 17.5a2 2 0 0 0 1.7 3h14.8a2 2 0 0 0 1.7-3L13.7 4.8a2 2 0 0 0-3.4 0zM12 9.5v4.2m0 3.3h.01'],
    help: ['questionmark.circle', 'help', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm-2.5-10a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5m0 2.7h.01'],
    bell: ['bell', 'notifications', 'M6 17V11a6 6 0 1 1 12 0v6l1.5 1.5h-15L6 17zm4 4h4'],
    lightbulb: ['lightbulb', 'lightbulb', 'M9.5 17.5c0-2.6-3.5-3.8-3.5-8a6 6 0 0 1 12 0c0 4.2-3.5 5.4-3.5 8zM10 20.5h4'],
    blinds: ['blinds.horizontal.closed', 'blinds', 'M4 4h16M5 8h14M5 12h14M5 16h14M5 4v12M19 4v12M12 16v4'],
    wifi: ['wifi', 'wifi', 'M3.5 9.5a12.5 12.5 0 0 1 17 0M6.8 13.2a7.8 7.8 0 0 1 10.4 0M10.2 16.8a2.8 2.8 0 0 1 3.6 0M12 19.2a.8.8 0 1 0 0-.01'],
    'wifi-off': ['wifi.slash', 'wifi_off', 'M4 4l16 16M3.5 9.5a12.5 12.5 0 0 1 4.8-2.6M12.5 6.4a12.5 12.5 0 0 1 8 3.1M6.8 13.2a7.8 7.8 0 0 1 3.4-1.8M15 11.7a7.8 7.8 0 0 1 2.2 1.5M10.2 16.8a2.8 2.8 0 0 1 3.6 0M12 19.2a.8.8 0 1 0 0-.01'],

    mail: ['envelope', 'mail', 'M4 6h16v12H4zM4 7l8 6 8-6'],
    chat: ['bubble.left', 'chat_bubble', 'M4 5h16v11H8l-4 4V5z'],
    send: ['paperplane', 'send', 'M4 11l16-7-6 16-3-6.5L4 11zm7 2.5L20 4'],
    phone: ['phone', 'call', 'M6 4h3l1.5 4-2 1.5a10 10 0 0 0 6 6l1.5-2 4 1.5v3c0 1-1 2-2 2C10.5 19.5 4.5 13.5 4 6c0-1 1-2 2-2z'],
    iphone: ['iphone', 'smartphone', 'M8.5 3h7A2.5 2.5 0 0 1 18 5.5v13a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 6 18.5v-13A2.5 2.5 0 0 1 8.5 3zm2 3h3m-3.7 12.2h4.4'],
    ipad: ['ipad.sizes', 'tablet_mac', 'M10.5 6.5h7a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-7a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2zM7.5 19H6.5a2 2 0 0 1-2-2V5.5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v.5'],
    watch: ['applewatch', 'watch', 'M9 6h6a2.5 2.5 0 0 1 2.5 2.5v7A2.5 2.5 0 0 1 15 18H9a2.5 2.5 0 0 1-2.5-2.5v-7A2.5 2.5 0 0 1 9 6zm.3 0l.7-3h4l.7 3m-5.4 12l.7 3h4l.7-3M17.5 9h1.2v2.8h-1.2'],
    laptop: ['laptopcomputer', 'laptop_mac', 'M4 6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v9H4V6zm-2 11h20'],
    inbox: ['tray', 'inbox', 'M4 6h16l-1.5 12h-13L4 6zm0 8h5l1.5 2h3L15 14h5'],
    calendar: ['calendar', 'calendar_today', 'M4 6h16v14H4zM4 10h16M8 3v4m8-4v4'],
    clock: ['clock', 'schedule', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm0-12v4.5l3 2'],
    tag: ['tag', 'sell', 'M4 4h7l9 9-7 7-9-9V4zm4.5 4.5h.01'],
    folder: ['folder', 'folder', 'M4 6h6l2 2h8v11H4V6z'],
    doc: ['doc', 'description', 'M6 3h8l4 4v14H6V3zm8 0v4h4M9 12h6M9 16h6'],
    layers: ['square.3.layers.3d', 'layers', 'M12 4l8 4-8 4-8-4 8-4zm-8 8l8 4 8-4M4 16l8 4 8-4'],

    wallet: ['wallet.bifold', 'account_balance_wallet', 'M4 7h15a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7zm0 0l12-3v3m4 5h-4v3h4'],
    card: ['creditcard', 'credit_card', 'M3 6h18v12H3zM3 10h18M7 15h3'],
    cart: ['cart', 'shopping_cart', 'M3 5h3l2 10h10l2-7H7M9.5 19h.01M17 19h.01'],
    bag: ['bag', 'shopping_bag', 'M6 8h12l-1 12H7L6 8zm3 0V6a3 3 0 0 1 6 0v2'],
    receipt: ['receipt', 'receipt_long', 'M6 3h12v18l-2-1.5L14 21l-2-1.5L10 21l-2-1.5L6 21V3zm3 5h6M9 12h6M9 16h4'],
    chart: ['chart.bar', 'bar_chart', 'M5 20V11M12 20V5M19 20v-6'],
    'trending-up': ['chart.line.uptrend.xyaxis', 'trending_up', 'M4 16l5-5 4 4 7-7m0 0h-5m5 0v5'],
    'trending-down': ['chart.line.downtrend.xyaxis', 'trending_down', 'M4 8l5 5 4-4 7 7m0 0h-5m5 0v-5'],
    qr: ['qrcode', 'qr_code_2', 'M4 4h6v6H4zm2.5 2.5h1v1h-1zM14 4h6v6h-6zm2.5 2.5h1v1h-1zM4 14h6v6H4zm2.5 2.5h1v1h-1zM14 14h2.2v2.2H14zm3.8 0H20v2.2h-2.2zM14 17.8h2.2V20H14zm3.8 0H20V20h-2.2z'],

    sun: ['sun.max', 'wb_sunny', 'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm0-12v2m0 12v2M4 12h2m12 0h2M6.3 6.3l1.4 1.4m8.6 8.6l1.4 1.4m0-11.4l-1.4 1.4M7.7 16.3l-1.4 1.4'],
    moon: ['moon.stars', 'dark_mode', 'M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z'],
    cloud: ['cloud', 'cloud', 'M7 18h10a4 4 0 0 0 .8-7.9A5.5 5.5 0 0 0 7.2 8.5 3.8 3.8 0 0 0 7 18z'],
    rain: ['cloud.rain', 'rainy', 'M7 15h10a3.5 3.5 0 0 0 .6-6.9A5 5 0 0 0 7.5 6.8 3.5 3.5 0 0 0 7 15zm1 3l-1 3m5-3l-1 3m5-3l-1 3'],
    wind: ['wind', 'air', 'M4 9h11a2.5 2.5 0 1 0-2.5-2.5M4 13h14a2.5 2.5 0 1 1-2.5 2.5M4 17h7'],
    waves: ['water.waves', 'waves', 'M3 9c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2M3 15c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2'],
    compass: ['safari', 'explore', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm3-11l-2 5-5 2 2-5 5-2z'],
    thermometer: ['thermometer.medium', 'device_thermostat', 'M14 14.8V6a2 2 0 1 0-4 0v8.8a3.5 3.5 0 1 0 4 0z'],
    drop: ['drop', 'water_drop', 'M12 4s6 6.5 6 10.5a6 6 0 1 1-12 0C6 10.5 12 4 12 4z'],
    leaf: ['leaf', 'eco', 'M5 19c2-7 7-12 14-14-1 8-5 13-12 14l-2 0zm0 0l6-6'],
    flame: ['flame', 'local_fire_department', 'M12 3c2 3 6 5.5 6 10a6 6 0 1 1-12 0c0-2.5 1.5-4.5 3-6 0 2 1 3 2 3 0-2.5 1-5 1-7z'],

    activity: ['waveform.path.ecg', 'ecg_heart', 'M3 12h4l2.5-6 4 12 2.5-6H21'],
    walk: ['figure.walk', 'directions_walk', 'M13 5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zm-2 4l2-1 2 3 2 1m-5-3l-2 5 3 5m-3-5l-3 4'],
    run: ['figure.run', 'directions_run', 'M15 5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3zm-5 4l3-1 3 2 2-1m-5 1l-2 4 4 2-1 4m-5-4l-3 2'],
    sleep: ['bed.double', 'bedtime', 'M4 17v-5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v5M4 15h16M7 10V8a1 1 0 0 1 1-1h3v3m2 0V7h3a1 1 0 0 1 1 1v2'],
    trophy: ['trophy', 'emoji_events', 'M7 4h10v5a5 5 0 0 1-10 0V4zM7 6H4v2a3 3 0 0 0 3 3M17 6h3v2a3 3 0 0 1-3 3M12 14v5M9 19h6'],
    target: ['target', 'track_changes', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zm0-4a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm0-3.5a.5.5 0 1 0 0-1 .5.5 0 0 0 0 1z'],

    globe: ['globe', 'language', 'M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM4 12h16M12 4c2.5 2.6 2.5 13.4 0 16M12 4c-2.5 2.6-2.5 13.4 0 16'],
    pin: ['mappin', 'location_on', 'M12 21s-6-6-6-11a6 6 0 1 1 12 0c0 5-6 11-6 11zm0-9a2 2 0 1 0 0-4 2 2 0 0 0 0 4z'],
    map: ['map', 'map', 'M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2V6zm5-2v14m6-12v14'],
    navigation: ['location', 'near_me', 'M4 11l15-7-7 15-2-6-6-2z'],
    plane: ['airplane', 'flight', 'M12 3v18M4 12l8-3 8 3M9 19l3-1.5L15 19'],
    train: ['tram', 'train', 'M6 5h12v11H6zM6 11h12M9 16l-2 4m8-4l2 4M9.5 13.5h.01M14.5 13.5h.01'],
    car: ['car', 'directions_car', 'M5 11l2-5h10l2 5v6H5v-6zm0 6v2m14-2v2M7.5 14h.01M16.5 14h.01'],
    utensils: ['fork.knife', 'restaurant', 'M7 4v7a2 2 0 0 0 4 0V4M9 4v16M16 4v16m0-16a3 3 0 0 1 3 3v4h-3'],
    coffee: ['cup.and.saucer', 'local_cafe', 'M5 8h11v6a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4V8zm11 1h2a2 2 0 0 1 0 4h-2M4 20h14'],
    ticket: ['ticket', 'confirmation_number', 'M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4V7zm6 0v10'],

    photo: ['photo', 'image', 'M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4M15.5 9h.01'],
    camera: ['camera', 'photo_camera', 'M4.5 7.5h3.2l1.6-2h5.4l1.6 2h3.2A2 2 0 0 1 21.5 9.5v8.5a2 2 0 0 1-2 2h-15a2 2 0 0 1-2-2V9.5a2 2 0 0 1 2-2zM12 16.8a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4z'],
    mic: ['mic', 'mic', 'M12 14a3 3 0 0 0 3-3V7a3 3 0 0 0-6 0v4a3 3 0 0 0 3 3zm-6-3a6 6 0 0 0 12 0m-6 6v3'],
    stop: ['stop.fill', 'stop', 'M7 5.5h10a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 17V7A1.5 1.5 0 0 1 7 5.5z'],
    play: ['play.fill', 'play_arrow', 'M8 5l11 7-11 7V5z'],
    pause: ['pause.fill', 'pause', 'M6.5 5h3.5a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H6.5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm7.5 0h3.5a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H14a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z'],
    'skip-next': ['forward.end.fill', 'skip_next', 'M6 6l8 6-8 6V6zm11 0v12'],
    'skip-prev': ['backward.end.fill', 'skip_previous', 'M18 6l-8 6 8 6V6zM7 6v12'],
    music: ['music.note', 'music_note', 'M10 18a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5zm2.5-2.5V6l6-1.5V14'],
    headphones: ['headphones', 'headphones', 'M4 13a8 8 0 0 1 16 0v5h-3v-5h3M4 13v5h3v-5H4'],
    volume: ['speaker.wave.2', 'volume_up', 'M5 10h3l4-4v12l-4-4H5v-4zm10.5-1a4.5 4.5 0 0 1 0 6m2.5-8.5a8 8 0 0 1 0 11'],
    book: ['book', 'menu_book', 'M4 6c2-1 5-1 8 1 3-2 6-2 8-1v13c-2-1-5-1-8 1-3-2-6-2-8-1V6zm8 1v13'],
    server: ['server.rack', 'dns', 'M5.5 4.5h13a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2V6.5a2 2 0 0 1 2-2zM5.5 13h13a2 2 0 0 1 2 2v2.5a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2V15a2 2 0 0 1 2-2zM7 7.75h.01M7 16.25h.01M11 7.75h6M11 16.25h6'],
    power: ['power', 'power_settings_new', 'M12 4v8M7.2 7a7 7 0 1 0 9.6 0'],
    cellular: ['cellularbars', 'signal_cellular_alt', 'M5 19v-3M9.7 19v-6M14.3 19v-9M19 19V6'],
    ethernet: ['cable.connector', 'settings_ethernet', 'M8 4h8v7H8zM10 11v3M14 11v3M12 14v6M10 4v3M14 4v3'],
    'shield-off': ['shield.slash', 'remove_moderator', 'M8 5l4-1.5L19 6v5c0 1.9-.6 3.6-1.5 5M5 7v4c0 5 3.5 8 7 9.5 1.7-.7 3.2-1.8 4.4-3.2M4 4l16 16'],
    bolt: ['bolt', 'bolt', 'M13 3L5 13h6l-1 8 8-10h-6l1-8z'],
    sparkle: ['sparkles', 'auto_awesome', 'M10 4l1.6 4.4L16 10l-4.4 1.6L10 16l-1.6-4.4L4 10l4.4-1.6L10 4zm8 10l.8 2.2L21 17l-2.2.8L18 20l-.8-2.2L15 17l2.2-.8L18 14z']
  };
  function svg(name, platform, filled) {
    var d = ICONS[name], android = platform === 'android';
    if (!d) return '<span class="pd-icon-missing" title="No drawing for “' + String(name).replace(/[&<>"']/g, '') + '”">▢</span>';
    return '<svg class="pd-icon' + (filled ? ' filled' : '') + '" data-key="' + name + '" viewBox="0 0 24 24" aria-hidden="true"><path d="' + (filled && name === 'clock' ? 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17zM11.1 7.6h1.8v4.4l2.9 1.9-1 1.5-3.7-2.5z' : android && d[3] ? d[3] : d[2]) + '"/></svg>';
  }
  function apply(root, platform) {
    Array.prototype.slice.call(root.querySelectorAll('i[data-icon]')).forEach(function (el) {
      var name = el.getAttribute('data-icon'), d = ICONS[name];
      el.innerHTML = svg(name, platform, el.hasAttribute('data-filled') || !!el.closest('.ios-tab') && name !== 'search' && !el.hasAttribute('data-outline'));
      el.setAttribute('aria-hidden', 'true'); el.classList.add('pd-i');
      if (d) { el.setAttribute('data-symbol-ios', d[0]); el.setAttribute('data-symbol-android', d[1]); }
    });
  }
  window.pdIcons = { apply: apply, svg: svg, names: function () { return Object.keys(ICONS).map(function (k) { return { name: k, sfSymbol: ICONS[k][0], materialSymbol: ICONS[k][1] }; }); } };
})();
