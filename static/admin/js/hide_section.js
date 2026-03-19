// Hide section field when O-Level or A-Level is selected (section not needed for both)
(function() {
    'use strict';
    
    function toggleSectionField() {
        var levelTypeSelect = document.getElementById('id_level_type');
        var sectionField = document.querySelector('.form-row .field-section');
        
        if (!levelTypeSelect || !sectionField) {
            return;
        }
        
        // Hide section for both O-Level and A-Level (not needed)
        if (levelTypeSelect.value === 'olevel' || levelTypeSelect.value === 'alevel') {
            sectionField.style.display = 'none';
        } else {
            sectionField.style.display = 'flex';
        }
    }
    
    // Run on page load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', toggleSectionField);
    } else {
        toggleSectionField();
    }
    
    // Run when level_type changes
    var levelTypeSelect = document.getElementById('id_level_type');
    if (levelTypeSelect) {
        levelTypeSelect.addEventListener('change', toggleSectionField);
    }
})();
