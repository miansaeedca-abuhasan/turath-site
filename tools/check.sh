#!/bin/bash
# LOCK for finished work (owner 01-12-2026): run the core regression tests before every push. Needs: python3 -m http.server 8765 &
# Usage: bash tools/check.sh   (stops at the first failure and says which test broke)
cd "$(dirname "$0")/.."
curl -s -o /dev/null http://localhost:8765/ || { (python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1; }
CORE="jami_sub_numbers hindi_translations urdu_translations14 loading_indicator updates_search_sorted sparse_translation_fallback musnad_abu_huraira_full sharh_tab_single_edition musnad_abu_huraira_takhrij_one_form musnad_abu_huraira_footnote_marks tafsir_muharrar_style tafsir_muharrar_tabs tafsir_muharrar_refs poster_footer_fit text_size_setting subbook_chapter_head_audio adab_titles_audio tirmidhi_second_translation jami_sub_english_1206 en_bn_twin_tabs_1206 muwatta_ansar_english contrast_fixes_1205 mishkat_three_editions zuhd_mubarak_full translation_never_off anwar_masabih_full anwar_muqaddima_urdu noor_intro_fix noor_para_toc noor_toc_glyphs noor_ayah_cards noor_refs_pages_glue sh133_fn_order mujam_fixes_1209 takhrij_digits_1209 takhrij_colon_numbers takhrij_translator_arabic takhrij_dot_end adhan_one_arabic_run arabic_single_brackets no_honorific_symbols_ur urdu_digit_font epub2_books noor_split_words noor_page_numbers contents_cards_ur siyar_front_tabs siyar_delete salaf_new_sections salaf_arabic_colour raheeq_corrections report_every_book fix_every_card raheeq_owner_corrected raheeq_tidy raheeq_verses list_back_scroll back_closes_top_layer note_sheet_back old_safari_no_lookbehind book_order_23nov book_order_rules one_work_one_row_1127 tafsir_verses_noor_lines sahih_jami_albani humaydi_tabs_ui fix_unnumbered_books seerat_encyclopedia_full no_mixed_language home_tile_order home_button_not_clipped quiz_centered quiz_design quiz_uniform_size thanks_ansar_all_books mishkat_urdu_second_translation pdf_annotations pdf_reader_ui misc_pdf_section tks_red_lafz takhrij_red_more takhrij_comma_red search_near_80 back_arrow_keeps_scroll back_keeps_jami_talkhis library_printed_numbers library_printed_numbers_all"
bad=0
for t in $CORE; do
  [ -f tests/$t.js ] || continue
  if ! timeout 150 node tests/$t.js >/tmp/check_$t.log 2>&1; then echo "BROKEN: $t  (see /tmp/check_$t.log)"; tail -3 /tmp/check_$t.log; bad=1; fi
done
[ $bad = 0 ] && echo "ALL CORE TESTS OK" || { echo "DO NOT PUSH"; exit 1; }
