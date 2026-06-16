const currentUrl = encodeURIComponent(window.location.href);

        var waEng = document.getElementById("whatsappLinkEng");
        if (waEng) {
            waEng.href = "https://wa.me/19294192722?text=Hi! I’m contacting you regarding " + currentUrl + " Kindly get back to me.";
        }
        
        var waTruk = document.getElementById("whatsappLinkTruk");
        if (waTruk) {
            waTruk.href = "https://wa.me/905444032369?text=Merhaba! Sizinle ilgili olarak iletişime geçiyorum " + currentUrl+ " Lütfen bana geri dönüş yapın.";     
        }

        var phoneWa = document.getElementById("phoneWhatsappLink");
        if (phoneWa) {
            phoneWa.href = "https://wa.me/19294192722?text=Hi! I’m contacting you regarding " + currentUrl + " Kindly get back to me.";
        }

siteUrl = '/';
        serving = 'production'
        const notif_public_key = "BBq6UzuonZ1fKCgwckDDOysHjmi2WOB7G_L9S3ywJ7Y0SYzD2beMH-XDhChsg4HzPqwRCwmu30VsuZ_zRvqK_MQ";
        const lang_in_use = ["ar","en","fr","de","ru","es","pt","uz","ky","sv","vi"];
        const lang_name_in_use = {"ar":"Arabic","en":"English","fr":"French","de":"German","ru":"Russian","es":"Spanish","pt":"Portuguese","uz":"Uzbek","ky":"Kyrgyz","sv":"Swedish","vi":"Vietnamese"};
        const baseCurrency = 'USD';
        const salusUrl = 'https://salusbot.healingvoyage.com/'
        const salusWidgetUrl = 'https://salus.healingvoyage.com/'

function loadScript(src) {
                let script = document.createElement('script');
                script.src = src;
                script.async = false;
                document.body.append(script);
            }
            var assetUrl = './';
            function loadsJS()
            {
                var scripts = ["assets\/build\/bs5\/home.js?v=8.2.1.1"];
                for (let i = 0; i < scripts.length; i++) {
                    const src = scripts[i];
                    loadScript(assetUrl+src);
                }
            }

            document.body.onload = (e) => {
                loadsJS();
            }

/* <![CDATA[ */
        function doGTranslate(lang_pair) {if(lang_pair.value)lang_pair=lang_pair.value;if(lang_pair=='')return;var lang=lang_pair.split('|')[1];var plang=location.pathname.split('/')[1];if(plang.length !=2 && plang.toLowerCase() != 'zh-cn' && plang.toLowerCase() != 'zh-tw')plang='en';if(lang == 'en')location.href=location.protocol+'//'+location.host+location.pathname.replace('/'+plang+'/', '/')+location.search;else location.href=location.protocol+'//'+location.host+'/'+lang+location.pathname.replace('/'+plang+'/', '/')+location.search;}
        /* ]]> */

// Configure the widget BEFORE loading it
        window.SALUS_CONFIG = {
            apiEndpoint: `${salusWidgetUrl}widget/api/classify`,
            tokenEndpoint: `${salusWidgetUrl}widget/api/token`,
            enableVoice: true,
            autoOpen: false,
        };